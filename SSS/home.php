<?php
include('database.php');
if (!isset($_SESSION['user'])) {
    header("Location: login.php");
    exit();
}
?>
<link rel="stylesheet" href="styles.css">
<div class="container">
    <h1>Welcome, <?php echo $_SESSION['user']; ?>!</h1>
    <a href="profile.php">Profile</a> | <a href="logout.php">Logout</a>
</div>
