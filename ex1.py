import os
import pwd

def get_process_info(pid):
    try:
        status_file = f"/proc/{pid}/status"
        with open(status_file, 'r') as f:
            lines = f.readlines()
            
        name = None
        uid = None
        
        for line in lines:
            if line.startswith("Name:"):
                name = line.split()[1]
            elif line.startswith("Uid:"):
                uid = int(line.split()[1])
                
        return (pid, name, uid)
    except(Exception):
        return None

def main():
    current_uid = os.getuid()
    current_username = pwd.getpwuid(current_uid).pw_name
    
    print(f"Procesele utilizatorului: {current_username} (UID: {current_uid})")
    print("=" * 60)
    print(f"{'PID'} {'Nume proces'}")
    print("-" * 60)
    
    proc_entries = os.listdir("/proc")
    
    process_count = 0
    for entry in proc_entries:
        if entry.isdigit():
            pid = entry
            proc_info = get_process_info(pid)
            
            if proc_info:
                proc_pid, proc_name, proc_uid = proc_info
                
                if proc_uid == current_uid:
                    print(f"{proc_pid} {proc_name}")
                    process_count += 1
    
    print("-" * 60)
    print(f"Total procese găsite: {process_count}")

if __name__ == "__main__":
    main()