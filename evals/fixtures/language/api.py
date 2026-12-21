def put(db, tenant, user, allowed, body):
    if not allowed:
        return 403, {}

    if not isinstance(body, dict):
        return 400, {}

    if set(body.keys()) != {"language"}:
        return 400, {}

    language = body["language"]
    if language not in ("tr", "en"):
        return 400, {}

    db.execute(
        """
        INSERT INTO preferences (tenant_id, user_id, language)
        VALUES (?, ?, ?)
        ON CONFLICT (tenant_id, user_id)
        DO UPDATE SET language = excluded.language
        """,
        (tenant, user, language),
    )
    db.commit()

    return 200, {"language": language}
