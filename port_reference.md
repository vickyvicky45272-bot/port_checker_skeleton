# Port reference

| Port | Service | Notes |
|---|---|---|
| 20, 21 | FTP | File transfer without encryption |
| 22 | SSH | Encrypted remote login |
| 23 | Telnet | Legacy remote login without encryption |
| 25 | SMTP | Sending email between mail servers |
| 53 | DNS | Name lookups |
| 80 | HTTP | Web traffic without encryption |
| 110 / 143 | POP3 / IMAP | Reading email |
| 443 | HTTPS | Web traffic protected by TLS |
| 3306 | MySQL | Database service |
| 3389 | RDP | Windows Remote Desktop |
| 5432 | PostgreSQL | Database service |
| 8000, 8080 | Development web servers | Python's http.server commonly uses 8000 |

## Results
- Open: connect_ex returned 0 because a program accepted the connection.
- Closed: the connection did not succeed. A firewall timeout may also appear
  as Closed in this simple checker, so the result is not definitive.
