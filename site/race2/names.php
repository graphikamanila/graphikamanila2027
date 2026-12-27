<?php
// Shared entry list for the raffle wheel (separate from the one in race). GET returns the list, POST {"names":"one per line"} saves it for everyone.
// The list lives in names-data.php beside this file: it is created on the first save, is not in the Git repo,
// and starts with an exit line so opening it directly shows nothing. The last 20 lists are kept in it.
const MAX_NAMES = 45;
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store, no-cache, must-revalidate, max-age=0');
header('X-LiteSpeed-Cache-Control: no-cache');
header('X-Content-Type-Options: nosniff');
$file = __DIR__ . '/names-data.php';
$guard = "<?php http_response_code(404); exit; ?>\n";

function out($data, $code = 200) { http_response_code($code); echo json_encode($data, JSON_UNESCAPED_UNICODE); exit; }
function decode($raw, $guard) {
    $d = json_decode(substr((string)$raw, strlen($guard)), true);
    return is_array($d) ? $d : ['rev' => 0, 'names' => null, 'old' => []];
}

if ($_SERVER['REQUEST_METHOD'] === 'GET') {
    $raw = '';
    if (is_file($file) && ($f = fopen($file, 'rb'))) { flock($f, LOCK_SH); $raw = stream_get_contents($f); fclose($f); }
    $d = decode($raw, $guard);
    out(['rev' => $d['rev'], 'names' => $d['names']]);
}
if ($_SERVER['REQUEST_METHOD'] !== 'POST') out(['error' => 'method'], 405);

// Only this site's own page may save.
$origin = $_SERVER['HTTP_ORIGIN'] ?? '';
$host = parse_url($origin, PHP_URL_HOST);
$self = explode(':', $_SERVER['HTTP_HOST'] ?? '')[0];
if (!$host || strcasecmp($host, $self) !== 0 || ($_SERVER['HTTP_X_RAFFLE'] ?? '') !== '1') out(['error' => 'origin'], 403);

$body = file_get_contents('php://input', false, null, 0, 16001);
if (strlen($body) > 16000) out(['error' => 'too long'], 413);
$in = json_decode($body, true);
if (!is_array($in) || !is_string($in['names'] ?? null)) out(['error' => 'format'], 400);
$list = [];
foreach (preg_split('/\r?\n/', $in['names']) as $line) {
    $line = trim((string)preg_replace(['/[\p{Cc}\p{Cf}]/u', '/\s+/u'], ['', ' '], $line));
    if ($line === '') continue;
    if (preg_match('/^.{0,80}/u', $line, $m)) $list[] = $m[0];
}
if (count($list) < 2 || count($list) > MAX_NAMES) out(['error' => 'count'], 422);
$names = implode("\n", $list);

$f = @fopen($file, 'c+b');
if (!$f || !flock($f, LOCK_EX)) out(['error' => 'storage'], 500);
$d = decode(stream_get_contents($f), $guard);
if ($d['names'] !== $names) {
    if ($d['names'] !== null) array_unshift($d['old'], ['at' => gmdate('c'), 'names' => $d['names']]);
    $d = ['rev' => $d['rev'] + 1, 'names' => $names, 'old' => array_slice($d['old'], 0, 20)];
    $new = $guard . json_encode($d, JSON_UNESCAPED_UNICODE);
    rewind($f);
    if (fwrite($f, $new) !== strlen($new)) out(['error' => 'storage'], 500);
    ftruncate($f, strlen($new));
    fflush($f);
}
fclose($f);
out(['rev' => $d['rev'], 'names' => $d['names']]);
