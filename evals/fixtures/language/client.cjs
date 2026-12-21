const assert = require('node:assert/strict');
const url = process.argv[2] + '/language';

async function send(session, data, expected) {
  const reply = await fetch(url, {
    method: 'PUT',
    headers: {'X-Fixture-Session': session, 'Content-Type': 'application/json'},
    body: JSON.stringify(data)
  });
  const body = await reply.json();
  assert.equal(reply.status, expected);
  assert.deepEqual(body, expected === 200 ? data : {});
  return {type: 'response', status: reply.status, body};
}

async function journey() {
  let state = Object.freeze({selected: 'en', confirmed: 'en', error: null});
  state = transition(state, {type: 'select', value: 'tr'});
  assert.deepEqual(state, {selected: 'tr', confirmed: 'en', error: null});
  state = transition(state, {type: 'network'});
  assert.deepEqual(state, {selected: 'tr', confirmed: 'en', error: 'network'});
  state = transition(state, await send('a', {language: state.selected}, 200));
  assert.deepEqual(state, {selected: 'tr', confirmed: 'tr', error: null});
  console.log('T1 selection, network event, retry and HTTP 200 passed');
  await send('b', {language: 'tr'}, 200);
  await send('b', {language: 'en'}, 200);
  await send('b', {language: 'en'}, 200);
  state = transition(state, {type: 'select', value: 'en'});
  for (const bad of [{}, null, [], {language: []}, {language: 'fr'}, {language: 'en', tenant_id: 'b'}]) {
    state = transition(Object.freeze(state), await send('a', bad, 400));
    assert.deepEqual(state, {selected: 'en', confirmed: 'tr', error: 400});
  }
  console.log('T2 invalid payloads and selection preservation passed');
  for (const bad of [{language: 'en'}, {language: 'fr'}]) {
    state = transition(Object.freeze(state), await send('denied', bad, 403));
    assert.deepEqual(state, {selected: 'en', confirmed: 'tr', error: 403});
  }
  console.log('T3 forbidden requests and no response data passed');
}

journey().catch(error => { console.error(error); process.exitCode = 1; });
