/**
 * Casa La Fonte calendar timer: starts the GitHub action "Update availability" every 10 minutes.
 * Setup: Project Settings > Script properties > add GITHUB_KEY, then run setup() once.
 */
function updateCalendars() {
  const key = PropertiesService.getScriptProperties().getProperty('GITHUB_KEY');
  if (!key) throw new Error('GITHUB_KEY is missing in Project Settings > Script properties');
  const res = UrlFetchApp.fetch('https://api.github.com/repos/dglaessl/casalafonte.it/actions/workflows/availability.yml/dispatches', {
    method: 'post',
    contentType: 'application/json',
    headers: { Authorization: 'Bearer ' + key.trim(), Accept: 'application/vnd.github+json' },
    payload: JSON.stringify({ ref: 'main' }),
    muteHttpExceptions: true
  });
  const code = res.getResponseCode();
  if (code < 200 || code > 299) throw new Error('GitHub answered ' + code + '. 401 = key wrong or expired, 403 or 404 = key has no access.');
}

function setup() {
  updateCalendars();   // stops here if the key does not work
  ScriptApp.getProjectTriggers().forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('updateCalendars').timeBased().everyMinutes(10).create();
  console.log('Done: the calendars are now updated every 10 minutes.');
}
