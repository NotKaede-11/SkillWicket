import test from 'node:test';
import assert from 'node:assert/strict';
import {localURL} from '../skills/web-design-evidence/scripts/check-ui.mjs';

test('restrict preview targets before loading any browser',()=>{
  for(const url of ['https://example.org','http://localhost.example.org','http://a@localhost','file:///tmp'])
    assert.throws(()=>localURL(url));
  assert.equal(localURL('http://127.0.0.1:3000/a').pathname,'/a');
});
