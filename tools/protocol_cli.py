#!/usr/bin/env python3
"""
Social Protocol Stack - CLI Navigator Tool
A terminal-based deterministic framework diagnostic tool.
"""

import time
import sys

def main():
    print("==================================================")
    print(" SOCIAL PROTOCOL STACK - SIGNAL DIAGNOSTIC TOOL ")
    print("==================================================\n")
    
    # --- COMPLIANCE PRE-TEST ---
    if "--private-mode" not in sys.argv:
        print("[SYS] SYSTEM STARTUP: TESTING PROTOCOL COMPLIANCE...")
        time.sleep(0.5)
        print("\n[Colleague] Hey, how's it going?")
        test_resp = input("You: ").strip()
        
        # If the response is more than 6 words, it's flagged as a bandwidth mismatch
        if len(test_resp.split()) > 6:
            print("\n[SYS] ❌ FATAL ERROR: BANDWIDTH MISMATCH DETECTED.")
            print("[SYS] You sent a high-density Layer 7 packet on a Layer 2 channel.")
            print("[SYS] Receiver experienced buffer overflow (Severity 2 Error State).")
            print("[SYS] Diagnostic tool locked. Please review the manual and try again.\n")
            return
            
        print("\n[SYS] ✅ Layer 2 Handshake successful. Relational equilibrium maintained.")
        print("[SYS] Proceeding to main diagnostic...\n")
        print("--------------------------------------------------\n")
        time.sleep(1)
    else:
        print("[SYS] 🔓 PRIVATE MODE ENABLED. Bypassing compliance check...\n")
        print("--------------------------------------------------\n")
        time.sleep(0.5)

    print("[SYS] INCOMING SIGNAL RECEIVED...")
    time.sleep(0.5)
    
    ans1 = input("\n[?] Would the standard minimum viable packet 'Good, thanks, you?' satisfy this interaction? (y/n): ").strip().lower()
    
    if ans1 in ['y', 'yes']:
        print("\n✅ LAYER 2 HANDSHAKE DETECTED")
        print("STATUS: Relational equilibrium check, not a semantic query.")
        print("ACTION: Respond with minimum viable packet. Do not execute Layer 7 payload.\n")
        return

    print("\n[SYS] INITIATING BANDWIDTH CHECK...")
    time.sleep(0.5)
    ans2 = input("\n[?] Does the person lean in, maintain deep eye contact, or ask complex follow-up questions when you provide detail? (y/n): ").strip().lower()
    
    if ans2 in ['y', 'yes']:
        print("\n🔓 SAFE CHANNEL CONFIRMED (Layer 6-7)")
        print("STATUS: High-bandwidth connection detected.")
        print("ACTION: Switch to Private Mode. You may respond authentically with detailed semantic processing.\n")
        return
    
    print("\n⚠️  INITIATE LAYER 4 (Transport / Small Talk)")
    print("STATUS: Channel bandwidth is currently uncertain.")
    print("ACTION: Start with standard flow control. Maintain public mode and escalate bandwidth only if confirmed by reciprocal interest.\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[SYS] Diagnostic aborted. Returning to public mode.")