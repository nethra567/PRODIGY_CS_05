#!/usr/bin/env python3
"""
=================================================================
                 GUI PACKET SNIFFER TOOL
=================================================================
LEGAL NOTICE:
Use this tool ONLY in authorized environments. Capturing packets
from networks without permission is illegal under cyber laws.
=================================================================
"""

import threading
import tkinter as tk
from tkinter import scrolledtext
from scapy.all import sniff, IP, Raw
import datetime

# Protocol names mapping
PROTOCOLS = {1: "ICMP", 6: "TCP", 17: "UDP"}

# ---- GUI Setup ----
window = tk.Tk()
window.title("Packet Sniffer - Educational Use Only")
window.geometry("800x500")
window.config(bg="#1b1b1b")

title_label = tk.Label(window, text="📡 Network Packet Sniffer (GUI Version)",
                       font=("Arial", 14, "bold"), fg="white", bg="#1b1b1b")
title_label.pack(pady=10)

output_box = scrolledtext.ScrolledText(window, width=95, height=25, bg="black", fg="lime",
                                       font=("Consolas", 10))
output_box.pack(pady=10)

sniffing = False

# ---- Packet Capture Logic ----
def analyze_packet(packet):
    if packet.haslayer(IP):
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        src = packet[IP].src
        dst = packet[IP].dst
        proto_num = packet[IP].proto
        protocol = PROTOCOLS.get(proto_num, "OTHER")

        payload = "No Payload"
        if packet.haslayer(Raw):
            payload = packet[Raw].load[:50]

        output = f"""
[{timestamp}]
SRC: {src}
DST: {dst}
PROTOCOL: {protocol}
PAYLOAD: {payload}
------------------------------------------------------------
"""
        output_box.insert(tk.END, output)
        output_box.see(tk.END)


def start_sniffing():
    global sniffing
    sniffing = True
    output_box.insert(tk.END, "\n[STARTED] Packet sniffing started...\n\n")

    def sniff_thread():
        sniff(prn=analyze_packet, store=False, stop_filter=lambda x: not sniffing)

    threading.Thread(target=sniff_thread, daemon=True).start()


def stop_sniffing():
    global sniffing
    sniffing = False
    output_box.insert(tk.END, "\n[STOPPED] Packet sniffing stopped.\n")


# ---- Buttons ----
start_btn = tk.Button(window, text="▶ START", command=start_sniffing,
                      bg="green", fg="white", width=15, font=("Arial", 12, "bold"))
start_btn.pack(side=tk.LEFT, padx=80, pady=10)

stop_btn = tk.Button(window, text="⏹ STOP", command=stop_sniffing,
                     bg="red", fg="white", width=15, font=("Arial", 12, "bold"))
stop_btn.pack(side=tk.RIGHT, padx=80, pady=10)

# ---- Run GUI ----
window.mainloop()
