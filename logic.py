import psutil

# ==================== PROCESS MANAGEMENT ====================

def get_processes():
    """Fetch a list of all running processes."""
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'username', 'memory_info', 'cpu_percent']):
        try:
            p_info = proc.info
            mem = p_info['memory_info'].rss / (1024 * 1024)
            processes.append({
                'pid': p_info['pid'],
                'name': p_info['name'],
                'user': p_info['username'],
                'memory': f"{mem:.2f} MB",
                'cpu': p_info['cpu_percent']
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass
    return processes

def terminate_process(pid):
    """Attempt to terminate a process by its PID."""
    try:
        process = psutil.Process(pid)
        process.terminate()
        return True, f"Process {pid} terminated successfully."
    except psutil.AccessDenied:
        return False, "Error: Permission denied. Try running as administrator."
    except psutil.NoSuchProcess:
        return False, "Error: Process no longer exists."
    except Exception as e:
        return False, f"Error: {str(e)}"

def kill_process(pid):
    """Force kill a process by its PID."""
    try:
        process = psutil.Process(pid)
        process.kill()
        return True, f"Process {pid} killed successfully."
    except psutil.AccessDenied:
        return False, "Error: Permission denied. Try running as administrator."
    except psutil.NoSuchProcess:
        return False, "Error: Process no longer exists."
    except Exception as e:
        return False, f"Error: {str(e)}"

# ==================== SYSTEM MONITORING ====================

def get_cpu_usage():
    """Get current CPU usage percentage."""
    return psutil.cpu_percent(interval=0.1)

def get_cpu_count():
    """Get CPU core count."""
    return {
        'physical': psutil.cpu_count(logical=False),
        'logical': psutil.cpu_count(logical=True)
    }

def get_memory_usage():
    """Get memory usage statistics."""
    mem = psutil.virtual_memory()
    return {
        "total": mem.total / (1024 ** 3),
        "used": mem.used / (1024 ** 3),
        "available": mem.available / (1024 ** 3),
        "percent": mem.percent
    }

def get_disk_usage():
    """Get disk usage statistics."""
    disk = psutil.disk_usage('/')
    return {
        "total": disk.total / (1024 ** 3),
        "used": disk.used / (1024 ** 3),
        "free": disk.free / (1024 ** 3),
        "percent": disk.percent
    }

def get_network_stats():
    """Get network I/O statistics."""
    net = psutil.net_io_counters()
    return {
        "sent": net.bytes_sent / (1024 ** 2),  # MB
        "received": net.bytes_recv / (1024 ** 2)  # MB
    }

def get_boot_time():
    """Get system boot time."""
    import datetime
    boot_time = psutil.boot_time()
    return datetime.datetime.fromtimestamp(boot_time).strftime("%Y-%m-%d %H:%M:%S")