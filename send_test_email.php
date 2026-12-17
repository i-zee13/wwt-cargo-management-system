<?php

require __DIR__.'/vendor/autoload.php';

$app = require_once __DIR__.'/bootstrap/app.php';
$app->make(Illuminate\Contracts\Console\Kernel::class)->bootstrap();

$to = $argv[1] ?? null;
if (! $to) {
    echo "Usage: php send_test_email.php you@example.com\n";
    exit(1);
}

echo 'Driver: Brevo API (SendInBlue helper)'.PHP_EOL;
echo 'API key set: '.(config('services.brevo.key') ? 'yes' : 'NO').PHP_EOL;
echo 'Sender: '.config('services.brevo.sender_email').' / '.config('services.brevo.sender_name').PHP_EOL;
echo 'Sending to: '.$to.PHP_EOL;

$html = '<p>WWC Brevo API test at '.now()->toDateTimeString().'</p>';
$ok = SendInBlue($to, 'Test', 'WWC Brevo API Test', $html);

if ($ok) {
    echo "SUCCESS\n";
    exit(0);
}

echo 'FAILED: '.(lastMailSendError() ?: 'unknown error').PHP_EOL;
exit(1);
