<?php
include('database.php');
if (!isset($_SESSION['user'])) {
    header("Location: login.php");
    exit();
}
if (isset($_POST['update'])) {
    $new_username = trim($_POST['username']);
    $sql = "UPDATE users SET username='$new_username' WHERE username='{$_SESSION['user']}'";
    if ($conn->query($sql) === TRUE) {
        $_SESSION['user'] = $new_username;
        $message = "Profile updated successfully!";
    } else {
        $message = "Error: " . $conn->error;
    }
}
if (isset($_POST['delete'])) {
    $sql = "DELETE FROM users WHERE username='{$_SESSION['user']}'";
    if ($conn->query($sql) === TRUE) {
        session_destroy();
        header("Location: register.php");
        exit();
    }
}
?>
<link rel="stylesheet" href="styles.css">
<div class="container">
    <h2>Profile</h2>
    <?php if (isset($message)) { echo "<p style='color:green;'>$message</p>"; } ?>
    <form method="POST" action="">
        <input type="text" name="username" placeholder="New Username" required>
        <button type="submit" name="update">Update Profile</button>
        <button type="submit" name="delete">Delete Account</button>
    </form>
    <a href="home.php">Back to Home</a>
</div>
