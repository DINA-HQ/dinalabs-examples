<?php

$apiKey = getenv('DINALABS_API_KEY');
if (!$apiKey) {
    fwrite(STDERR, "Set DINALABS_API_KEY environment variable first.\n");
    exit(1);
}

$payload = json_encode([
    'model' => 'dinalabs/auto',
    'messages' => [
        ['role' => 'user', 'content' => 'سلام! یک جملهٔ کوتاه به فارسی بنویس.'],
    ],
], JSON_UNESCAPED_UNICODE);

$ch = curl_init('https://api.dinalabs.ir/v1/chat/completions');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_HTTPHEADER => [
        "Authorization: Bearer {$apiKey}",
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => $payload,
    CURLOPT_TIMEOUT => 60,
]);

$response = curl_exec($ch);
if ($response === false) {
    fwrite(STDERR, 'cURL error: ' . curl_error($ch) . "\n");
    exit(1);
}
curl_close($ch);

$data = json_decode($response, true);
echo ($data['choices'][0]['message']['content'] ?? $response) . "\n";
