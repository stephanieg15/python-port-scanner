
# Python Port Scanner

A simple TCP port scanner written in Python — my first from-scratch 
security tool, built while learning cybersecurity fundamentals.

## Ethical use

This tool is for **educational purposes only**. Only scan systems you 
own or have explicit written permission to test. Scanning systems you 
don't have permission to scan is illegal in many jurisdictions.

## What it does

Scans a host for open TCP ports and prints which ones are open.

## Requirements

- Python 3.8+
- No external dependencies 

## Usage

```bash
# scan common ports on localhost
python3 port_scanner.py 127.0.0.1 -p 1-1024

# scan a single port
python3 port_scanner.py 127.0.0.1 -p 80

# custom timeout
python3 port_scanner.py 127.0.0.1 -p 1-100 -t 2.0
```

### Options

| Flag | Description | Default |
|------|-------------|---------|
| `host` | Target hostname or IP | (required) |
| `-p`, `--ports` | Port or range (`80` or `1-1024`) | `1-1024` |
| `-t`, `--timeout` | Timeout in seconds | `1.0` |

## Example output

![Port scanner output](screenshot.png)

## What I learned

- How TCP connections work at the socket level (`socket.connect_ex`)
- Why timeouts matter, without one a closed port can hang forever
- How `argparse` makes a script actually usable from the command line
- I tested the open-port path by running `python3 -m http.server 8000` in a 
  second terminal and scanning `127.0.0.1`, seeing `[+] 8000/tcp open` 
  confirmed the scanner works end to end
- Scanning 1–100 was fast on localhost, but a full 1–1024 scan is noticeably 
  slower single-threaded, which is why threading is the next step

## Future improvements

- [ ] Add threading for faster scans
- [ ] Add banner grabbing (read the service banner from open ports)
- [ ] Add a `--json` output flag
- [ ] Support UDP scanning

## License

MIT

