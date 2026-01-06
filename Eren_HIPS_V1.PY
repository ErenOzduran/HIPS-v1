import os
import subprocess
import signal
import time
import json
import logging
from datetime import datetime

cpu_threshold = 45.0

class config:
    def __init__(self):
        config_file = "config.json"
        self.filename = config_file
        self.whitelist = []
        self.load_config()

    def load_config(self):
        if os.path.exists(self.filename):
            try:
                with open (self.filename,'r') as f:
                    data = json.load(f)
                    self.whitelist = data.get("whitelist",[])
            except json.JSONDecodeError:
                print("ERROR !!! config can't read !!!!")
                self.whitelist = []
        else:
            self.save_config() 

    def save_config(self):
        with open (self.filename,'w') as f:
            json.dump({"whitelist":self.whitelist},f,indent = 4)                      

    def add_whitelist(self,process_name):
        if process_name not in self.whitelist:
            self.whitelist.append(process_name)
            self.save_config()
            print(f"{process_name} added to whitelist")

    def get_whitelist(self):
        return self.whitelist    
    
class HIPS:
    def __init__(self):
        log_file = "hips_log.txt"
        self.config_manager = config()
        self.system_safe_list = ["systemd", "init", "Xorg", "gnome-shell", "pulseaudio","ps","python3"]
        self.mypid = os.getpid()
        logging.basicConfig(filename=log_file, level=logging.INFO, 
                            format='%(asctime)s - %(message)s') 
           
    def log_event(self,message,level = "INFO"):
        print(f"[{level} {message}]")
        logging.info(f"[{level}] {message}")

    def get_workingprocess(self):
        process = []
        try:
            result = subprocess.run(["ps","aux"],capture_output = True,text= True)
            lines = result.stdout.splitlines()
            for line in lines[1:]:
                parts = line.split()
                if len(parts)<11:
                    continue

                try:
                    pid = int(parts[1])
                    cpu = float(parts[2])
                    name = os.path.basename(parts[10])
                    process.append({"pid": pid, "cpu": cpu, "name": name})
                except ValueError:
                    continue    
        except Exception as e:
            self.log_event(f"ERROR: {e}")          
        return process    
    
    def learn_starting(self):
        processes = self.get_workingprocess()
        for p in processes:
            if p['cpu'] > cpu_threshold:
                self.config_manager.add_whitelist(p['name'])

    def killprocess(self,process):
        self.log_event(f"ALARM: {process['name']} (CPU: %{process['cpu']}) is over %45")

        try:
            os.kill(process['pid'], signal.SIGKILL)
            self.log_event(f"Intervention: {process['name']} (PID: {process['pid']}) is killed.", "SUCCESS")
        except Exception as e:
            self.log_event(f"Error: {process['name']} can't killed. Hata: {e}", "FAIL")

    def monitoring(self):
        check_interval = 3
        self.log_event("HIPS ACTIVE")      
        try:
            while True:
                self.config_manager.load_config()
                whitelist = self.config_manager.get_whitelist()               
                current_procs = self.get_workingprocess()

                for p in current_procs:
                    if p['pid'] == self.mypid: 
                        continue
                    
                    if p['cpu'] > cpu_threshold:
                        
                        is_safe = (p['name'] in whitelist) or \
                                  any(s in p['name'] for s in self.system_safe_list)
                        
                        if not is_safe:
                            self.killprocess(p)
                            
                time.sleep(check_interval)
                
        except KeyboardInterrupt:
            print("\nEXIT") 

if __name__ == "__main__":

    if os.geteuid() != 0:
            print("WARNING! Start with 'sudo'")
    
    protect = HIPS()   
    protect.learn_starting()    
    protect.monitoring()               