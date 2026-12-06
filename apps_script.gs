// Birthday Party Mission — Google Sheet connector (members + class board letters)
// Paste into: Google Sheet > Extensions > Apps Script (replace everything).
// After any change: Deploy > Manage deployments > Edit > Version: New version > Deploy.

const TABS = {
  users: ['username', 'password', 'nickname', 'created_at', 'last_login'],
  letters: ['nickname', 'letter', 'font', 'paper', 'color', 'created_at'],
};

function getSheet_(name) {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(name);
  if (!sh) sh = ss.insertSheet(name);
  sh.getRange(1, 1, sh.getMaxRows(), TABS[name].length).setNumberFormat('@'); // plain text
  if (sh.getLastRow() === 0) sh.appendRow(TABS[name]);
  return sh;
}

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

// GET ?sheet=users (default) or ?sheet=letters
function doGet(e) {
  const name = (e && e.parameter && e.parameter.sheet) === 'letters' ? 'letters' : 'users';
  const headers = TABS[name];
  const values = getSheet_(name).getDataRange().getDisplayValues();
  const rows = values.slice(1).map(r => {
    const o = {};
    headers.forEach((h, i) => (o[h] = r[i] || ''));
    return o;
  });
  return json_(rows);
}

// POST {action: "signup" | "login" | "post_letter", ...}
function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const body = JSON.parse(e.postData.contents);

    if (body.action === 'signup' || body.action === 'login') {
      const sh = getSheet_('users');
      const ids = sh.getDataRange().getDisplayValues().slice(1).map(r => r[0]);
      if (body.action === 'signup') {
        if (ids.includes(body.username)) return json_({ ok: false, error: 'taken' });
        sh.appendRow([body.username, body.password, body.nickname, body.created_at, '']);
        return json_({ ok: true });
      }
      const i = ids.indexOf(body.username);
      if (i === -1) return json_({ ok: false, error: 'not found' });
      sh.getRange(i + 2, 5).setValue(body.time);
      return json_({ ok: true });
    }

    if (body.action === 'post_letter') {
      getSheet_('letters').appendRow([body.nickname, body.letter, body.font, body.paper, body.color, body.created_at]);
      return json_({ ok: true });
    }

    return json_({ ok: false, error: 'unknown action' });
  } finally {
    lock.releaseLock();
  }
}
