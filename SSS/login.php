<?php
include('database.php');
if (isset($_SESSION['user'])) {
    header("Location: home.php");
    exit();
}
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    $username = trim($_POST['username']);
    $password = trim($_POST['password']);
    $sql = "SELECT * FROM users WHERE username='$username'";
    $result = $conn->query($sql);
    if ($result->num_rows > 0) {
        $row = $result->fetch_assoc();
        if (password_verify($password, $row['password'])) {
            $_SESSION['user'] = $row['username'];
            header("Location: home.php");
            exit();
        } else {
            $error = "Invalid password.";
        }
    } else {
        $error = "User not found.";
    }
}
?>
<link rel="stylesheet" href="styles.css">
<div class="container">
    <h2>Login</h2>
    <?php if (isset($error)) { echo "<p style='color:red;'>$error</p>"; } ?>
    <form method="POST" action="">
        <input type="text" name="username" placeholder="Username" required>
        <input type="password" name="password" placeholder="Password" required>
        <button type="submit">Login</button>
    </form>
    <a href="register.php">New user? Register</a>
</div>

<!-- home.php - Home Page (Restricted) -->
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