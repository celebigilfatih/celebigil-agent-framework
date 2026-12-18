"""Windows-only helpers for the installer and the user-level release client."""
from contextlib import contextmanager
import ctypes
from ctypes import wintypes
import hashlib
import os
from pathlib import Path
import re
import stat
import subprocess
import sys

SYSTEM = Path(os.environ["SystemRoot"]) / "System32"
KERNEL = ctypes.WinDLL("kernel32", use_last_error=True)


def linked(path):
    # lstat handles junctions on Python 3.11, before Path.is_junction existed.
    try:
        return bool(path.lstat().st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT)
    except FileNotFoundError:
        return False


def identity(path):
    return hashlib.sha256(str(path.resolve()).casefold().encode("utf-8")).hexdigest()[:24]


@contextmanager
def exclusive(directory):
    # Hold the named object until the last handle closes, including on process exit.
    create = KERNEL.CreateMutexW
    create.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
    create.restype = wintypes.HANDLE
    close = KERNEL.CloseHandle
    close.argtypes = [wintypes.HANDLE]
    close.restype = wintypes.BOOL
    ctypes.set_last_error(0)
    handle = create(None, False, "Global\\CelebigilCAF-" + identity(directory))
    error = ctypes.get_last_error()
    if not handle:
        raise ctypes.WinError(error)
    try:
        if error == 183:  # ERROR_ALREADY_EXISTS
            raise BlockingIOError("Başka bir CAF işlemi çalışıyor")
        yield
    finally:
        close(handle)


def protect_backup(folder):
    # Restrict the empty directory before putting any configuration inside.
    result = subprocess.run([SYSTEM / "whoami.exe", "/user", "/fo", "csv", "/nh"],
                            capture_output=True, check=True, timeout=15)
    sid = re.search(rb'"(S-1-[0-9-]+)"\s*$', result.stdout)
    if not sid:
        raise OSError("Windows kullanıcı kimliği okunamadı")
    subprocess.run([SYSTEM / "icacls.exe", folder, "/inheritance:r", "/grant:r",
                    "*" + sid[1].decode("ascii") + ":(OI)(CI)F"],
                   capture_output=True, check=True, timeout=15)


def replace(tmp, path):
    if not path.exists():
        os.rename(tmp, path)
        return
    # Preserve the existing file's DACL, including locally restricted guides.
    replace_file = KERNEL.ReplaceFileW
    replace_file.argtypes = [wintypes.LPCWSTR] * 3 + [wintypes.DWORD, wintypes.LPVOID, wintypes.LPVOID]
    replace_file.restype = wintypes.BOOL
    if not replace_file(str(path), str(tmp), None, 0, None, None):
        raise ctypes.WinError(ctypes.get_last_error())


# All user-dependent values are passed as environment data, never as PowerShell source.
TASK = r"""
$ErrorActionPreference = 'Stop'
$service = New-Object -ComObject 'Schedule.Service'
$service.Connect()
$folder = $service.GetFolder('\')
$name = $env:CAF_TASK_NAME
$mode = $env:CAF_TASK_MODE
$sid = [Security.Principal.WindowsIdentity]::GetCurrent().User.Value
$owner = 'Celebigil Agent Framework / ' + $sid
$exe = $env:CAF_TASK_EXE
$arguments = $env:CAF_TASK_ARGS
$task = $null
try { $task = $folder.GetTask($name) }
catch {
    if ($_.Exception.GetBaseException().HResult -ne -2147024894) { throw }
}
function IsCurrentUser([string]$value) {
    if ($value -eq $sid) { return $true }
    $account = New-Object Security.Principal.NTAccount($value)
    return $account.Translate([Security.Principal.SecurityIdentifier]).Value -eq $sid
}
if ($null -ne $task) {
    $d = $task.Definition
    if ($d.RegistrationInfo.Description -ne $owner -or
        $d.Principal.LogonType -ne 3 -or $d.Principal.RunLevel -ne 0 -or
        -not (IsCurrentUser $d.Principal.UserId) -or
        $d.Actions.Count -ne 1 -or $d.Actions.Item(1).Type -ne 0 -or
        $d.Actions.Item(1).Path -ne $exe -or $d.Actions.Item(1).Arguments -cne $arguments -or
        $d.Triggers.Count -ne 2) { exit 12 }
    $login = $d.Triggers.Item(1)
    $timer = $d.Triggers.Item(2)
    if ($login.Type -ne 9 -or -not (IsCurrentUser $login.UserId) -or
        $timer.Type -ne 1 -or $timer.Repetition.Interval -ne 'PT6H' -or
        $timer.Repetition.Duration -or -not $timer.Enabled -or -not $login.Enabled) { exit 12 }
    if ($mode -eq 'disable') {
        $folder.DeleteTask($name, 0)
        'off'
    } else {
        if (-not $task.Enabled) {
            if ($mode -eq 'status') { 'off'; exit 0 }
            $task.Enabled = $true
        }
        'on'
    }
} elseif ($mode -eq 'enable') {
    $d = $service.NewTask(0)
    $d.RegistrationInfo.Description = $owner
    $d.Principal.UserId = $sid
    $d.Principal.LogonType = 3
    $d.Principal.RunLevel = 0
    $d.Settings.StartWhenAvailable = $true
    $d.Settings.DisallowStartIfOnBatteries = $false
    $d.Settings.StopIfGoingOnBatteries = $false
    $d.Settings.MultipleInstances = 2
    $login = $d.Triggers.Create(9)
    $login.UserId = $sid
    $timer = $d.Triggers.Create(1)
    $timer.StartBoundary = (Get-Date).AddHours(6).ToString('yyyy-MM-ddTHH:mm:ss')
    $timer.Repetition.Interval = 'PT6H'
    $exec = $d.Actions.Create(0)
    $exec.Path = $exe
    $exec.Arguments = $arguments
    $null = $folder.RegisterTaskDefinition($name, $d, 2, $sid, $null, 3)
    'on'
} else { 'off' }
"""


def task_name(home):
    return "Celebigil-CAF-Update-" + identity(home)


def schedule(home, script, action):
    shell = SYSTEM / "WindowsPowerShell/v1.0/powershell.exe"
    interpreter = Path(sys.executable)
    # Use the same interpreter for registration, inspection and removal.
    env = dict(os.environ, CAF_TASK_NAME=task_name(home), CAF_TASK_MODE=action,
               CAF_TASK_EXE=str(interpreter),
               CAF_TASK_ARGS=subprocess.list2cmdline(["-I", "-B", "-X", "utf8", str(script), "auto"]))
    result = subprocess.run([shell, "-NoLogo", "-NonInteractive", "-NoProfile", "-Command", TASK],
                            capture_output=True, env=env, timeout=45)
    if result.returncode == 12:
        raise OSError("Mevcut Windows görevi farklı. Yerel ayar korunuyor.")
    if result.returncode or result.stdout.strip() not in (b"on", b"off"):
        if os.environ.get("GITHUB_ACTIONS") == "true":
            print(result.stderr.decode("utf-8", "replace")[:500], file=sys.stderr)
        raise OSError("Windows Görev Zamanlayıcı erişimini ve kullanıcı izinlerini kontrol edin.")
    return result.stdout.strip() == b"on"
