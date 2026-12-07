import serial
import serial.tools.list_ports

BAUD = 9600

_port = None
_buffer = b""


def list_ports():
    return [p.device for p in serial.tools.list_ports.comports()]


def connect(port_name):
    global _port, _buffer
    disconnect()
    _port = serial.serial_for_url(port_name, BAUD, timeout=0)
    _buffer = b""


def disconnect():
    global _port, _buffer
    if _port is not None:
        _port.close()
    _port = None
    _buffer = b""


def is_connected():
    return _port is not None and _port.is_open


def send_command(name, value):
    if not is_connected():
        return
    _port.write(f"{name}:{int(value)}\n".encode())


def parse_line(line):
    line = line.strip()
    if line.startswith("ERR:"):
        return {"error": line[4:]}
    try:
        values = dict(part.split(":") for part in line.split(";"))
        return {
            "temperature": float(values["TEMP"]),
            "heater": values["HEATER"] == "1",
            "cooler": values["COOLER"] == "1",
        }
    except (ValueError, KeyError):
        return None


def read_data():
    global _buffer
    if not is_connected():
        return None
    _buffer += _port.read(_port.in_waiting or 1)
    *lines, _buffer = _buffer.split(b"\n")
    result = None
    for raw in lines:
        parsed = parse_line(raw.decode(errors="ignore"))
        if parsed is not None:
            result = parsed
    return result
