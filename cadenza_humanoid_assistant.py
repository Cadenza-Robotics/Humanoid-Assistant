import cadenza
import time
import sys
import argparse

from speech_to_text import SpeechToText
from nlp_parser import NlpParser

def main(mode, ip_address=None, ssh_key=None):
    g1 = cadenza.g1()
    stt = SpeechToText()
    parser = NlpParser()

    if mode == "sim":
        print("Running Cadenza-Humanoid-Assistant in simulation mode...")
        try:
            while True:
                command_text = stt.listen_and_transcribe()
                if command_text:
                    if command_text.lower() == "stop":
                        print("Stopping simulation.")
                        break
                    
                    actions_to_take = parser.parse_command(command_text)
                    if actions_to_take:
                        cadenza_actions = []
                        for action_name, params in actions_to_take:
                            # Dynamically get the Cadenza G1 action method
                            cadenza_action_method = getattr(g1, action_name)
                            cadenza_actions.append(cadenza_action_method(**params))
                        
                        print(f"Simulating actions: {[a.name for a in cadenza_actions]}")
                        # In simulation, we can directly run the actions
                        g1.run(cadenza_actions)
                    else:
                        print("No actions parsed from command.")
                time.sleep(0.1) # Small delay to prevent busy-waiting

        except KeyboardInterrupt:
            print("Simulation stopped by user.")

    elif mode == "deploy":
        if not ip_address:
            print("Error: IP address is required for deployment mode.")
            sys.exit(1)

        print(f"Deploying Cadenza-Humanoid-Assistant to G1 robot at {ip_address}...")
        try:
            # Establish bridge connection
            if ssh_key:
                bridge = g1.deploy_ssh_bridge(host=ip_address, key=ssh_key)
            else:
                # Assuming DDS direct if no SSH key is provided
                bridge = g1.deploy_dds_direct(host=ip_address)

            while True:
                command_text = stt.listen_and_transcribe()
                if command_text:
                    if command_text.lower() == "stop":
                        print("Stopping deployment.")
                        break

                    actions_to_take = parser.parse_command(command_text)
                    if actions_to_take:
                        for action_name, params in actions_to_take:
                            print(f"Sending action to robot: {action_name} with {params}")
                            # Dynamically get the Cadenza G1 action method
                            cadenza_action_method = getattr(g1, action_name)
                            bridge.send_action(cadenza_action_method(**params))
                            time.sleep(2) # Wait for action to complete
                    else:
                        print("No actions parsed from command.")
                time.sleep(0.1) # Small delay to prevent busy-waiting

        except KeyboardInterrupt:
            print("Deployment stopped by user.")
        except Exception as e:
            print(f"An error occurred during deployment: {e}")
        finally:
            if 'bridge' in locals():
                bridge.estop()

    else:
        print("Invalid mode. Use 'sim' or 'deploy'.")
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Cadenza-Humanoid-Assistant: Voice-Controlled G1 Task Execution.")
    parser.add_argument("mode", choices=["sim", "deploy"], help="Operation mode: 'sim' for simulation, 'deploy' for real robot.")
    parser.add_argument("--ip", help="IP address of the G1 robot (required for deploy mode).")
    parser.add_argument("--key", help="Path to SSH private key (optional for deploy mode, for SSH bridge).")
    
    args = parser.parse_args()

    main(args.mode, args.ip, args.key)
