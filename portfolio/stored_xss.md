Title: Stored Cross-Site Scripting (XSS)

Target: http://testphp.vulnweb.com/comment.php

Summary: A Stored XSS vulnerability exists where user input is not
sanitized.

Steps: 1. Enter
2.  Submit comment
3.  Reload page

Impact: Session hijacking, data theft

Fix: Sanitize input, use CSP
