Title: IDOR Vulnerability

Target: http://example.com/profile?id=1

Summary: Users can access other profiles by changing ID.

Steps: 1. Change id=1 to id=2

Impact: Data leakage

Fix: Add authorization checks
