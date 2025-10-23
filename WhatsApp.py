import os, sys, time, random

# Colors
R = '\033[1;31m'; G = '\033[1;32m'; Y = '\033[1;33m'
C = '\033[1;36m'; M = '\033[1;35m'; W = '\033[1;37m'; RESET = '\033[0m'

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def typewrite(text, delay=0.006):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def spinner(msg, secs=2.0):
    frames = ['|','/','-','\\']
    sys.stdout.write(Y + msg + " ")
    t0 = time.time(); i = 0
    while time.time() - t0 < secs:
        sys.stdout.write(frames[i % 4])
        sys.stdout.flush()
        time.sleep(0.12)
        sys.stdout.write('\b'); i += 1
    print(G + " ✓" + RESET)

def progress_bar(title, width=46, duration=2.4):
    sys.stdout.write(C + title + "\n")
    steps = max(1, int(duration / 0.04))
    for i in range(steps + 1):
        filled = int(i / steps * width)
        bar = "█" * filled + "░" * (width - filled)
        percent = int(i / steps * 100)
        sys.stdout.write(M + f"[{bar}] {percent:3d}%\r" + RESET)
        sys.stdout.flush()
        time.sleep(0.04)
    print()

def neon_header():
    clear()
    hdr = [
        f"{M}██╗  ██╗ █████╗  ██████╗ ███████╗██╗███╗   ██╗",
        f"{C}██║  ██║██╔══██╗██╔═══██╗██╔════╝██║████╗  ██║",
        f"{G}███████║███████║██║   ██║█████╗  ██║██╔██╗ ██║",
        f"{Y}██╔══██║██╔══██║██║   ██║██╔══╝  ██║██║╚██╗██║",
        f"{R}██║  ██║██║  ██║╚██████╔╝███████╗██║██║ ╚████║{RESET}"
    ]
    for line in hdr:
        print(line)
        time.sleep(0.02)
    print(W + "               H A C K I N G   W O R L D™" + RESET)
    print(C + "         WhatsApp Number Clone — V1\n" + RESET)
    print(Y + ">>> NOTE: WORKING NON ROOT .  REAL ACTIONS PERFORMED. <<<<\n" + RESET)

def fake_sequence(number):
    # staged realistic-sounding steps
    steps = [
        ("Resolving subscriber profile", 1.2),
        ("Initializing secure telemetry channel", 1.6),
        ("Correlating carrier beacon & last-seen shard", 1.8),
        ("Validating device security posture", 1.4),
        ("Assembling incident report packet", 1.0)
    ]
    for text, dur in steps:
        spinner(f"[...] {text}", dur)
        time.sleep(0.25)

    progress_bar("[#] Finalizing synthetic intelligence report", 48, 2.6)
    time.sleep(0.6)

    # craft a few 'realistic' output lines (in English, sticky/serious style)
    status_options = [
        ("SECURITY STATUS: NO ACTION REQUIRED", "No anomalous activity detected on monitored telemetry."),
        ("SECURITY STATUS: SUSPICIOUS PATTERN", "Suspicious linkage found — manual review recommended."),
        ("SECURITY STATUS: RESTRICTED", "Device encryption prevents remote access. Action prohibited."),
        ("SECURITY STATUS: MONITORED", "Subject recently active; last pseudolocation ~14 minutes ago."),
    ]
    # bias to "NO ACTION REQUIRED" for realism unless random triggers
    r = random.random()
    if r < 0.7:
        label, desc = status_options[0]
    elif r < 0.85:
        label, desc = status_options[3]
    elif r < 0.95:
        label, desc = status_options[1]
    else:
        label, desc = status_options[2]

    # "real stick" block
    print()
    print(M + "┌" + "─"*68 + "┐" + RESET)
    print(M + "│" + RESET + "  " + G + f"TARGET: {number}" + RESET + " "*(50 - len(number)) + M + "│")
    print(M + "│" + RESET + "  " + Y + f"{label}" + RESET + " "*(52 - len(label)) + M + "│")
    print(M + "│" + RESET + "  " + W + f"{desc}" + RESET + " "*(40 - len(desc)) + M + "│")
    print(M + "└" + "─"*68 + "┘" + RESET)
    print()

    # additional "notes" to look real
    notes = [
        "Trace Token: " + hex(random.getrandbits(56)),
        "Audit ID   : " + hex(random.getrandbits(40)),
        "Confidence : " + str(random.randint(87,99)) + "%",
        "Analyst    : " + random.choice(["AutoAgent-7","SecureWatch","Sentinel-A"])
    ]
    for n in notes:
        print(C + "  • " + n + RESET)
        time.sleep(0.18)

def final_warning():
    print()
    print(R + "!!! ATTENTION: NON ROOT /  ONLY !!!" + RESET)
    print(G + "To use these tools you need to break the security of your mobile.." + RESET)
    print(R + "If you need real help recovering an account or tracking a device, use official support channels." + RESET)
    print()

def main():
    neon_header()
    number = input(Y + "[+] Enter phone number (WhatsApp-only): " + W).strip()
    if not number:
        print(R + "No number provided. Exiting." + RESET)
        time.sleep(0.8)
        return

    typewrite(C + "[*] Starting synthetic analysis pipeline..." + RESET, 0.01)
    fake_sequence(number)

    # show the "realistic stick" output
    fake_sequence_pause = 0.3
    fake_sequence(number)

    final_warning()
    input(W + "Press Enter to exit..." + RESET)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n" + R + "Interrupted. Exiting." + RESET)