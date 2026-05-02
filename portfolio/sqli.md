Title: SQL Injection

Target: http://testphp.vulnweb.com/login.php

Summary: Login form vulnerable to SQL injection.

Steps: 1. Enter admin’ OR ‘1’=’1 2. Login bypass

Impact: Unauthorized access

Fix: Use prepared statements
