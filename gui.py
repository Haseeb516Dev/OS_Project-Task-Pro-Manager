import customtkinter as ctk
from tkinter import messagebox
import logic
# Set appearance
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class SystemManagerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("System Manager Pro")
        self.geometry("900x650")
        self.resizable(True, True)
        
        # Configure grid weight
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)
        
        # Header
        self.create_header()
        
        # Tabview
        self.tabview = ctk.CTkTabview(self, width=850, height=550)
        self.tabview.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="nsew")
        
        # Add tabs
        self.tabview.add("System Monitor")
        self.tabview.add("Process Manager")
        
        # Initialize tabs
        self.init_system_monitor_tab()
        self.init_process_manager_tab()
        
        # Start updates
        self.update_system_monitor()
        self.update_process_list()
    
    def create_header(self):
        """Create the header section."""
        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="ew")
        
        title = ctk.CTkLabel(
            header_frame, 
            text="⚙️ System Manager Pro",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title.pack(side="left")
        
        # System info
        cpu_cores = logic.get_cpu_count()
        info = ctk.CTkLabel(
            header_frame,
            text=f"Cores: {cpu_cores['physical']}P/{cpu_cores['logical']}L",
            font=ctk.CTkFont(size=12),
            text_color="gray"
        )
        info.pack(side="right", padx=10)
    
    # ==================== SYSTEM MONITOR TAB ====================
    
    def init_system_monitor_tab(self):
        """Initialize the System Monitor tab."""
        tab = self.tabview.tab("System Monitor")
        
        # Main container
        container = ctk.CTkScrollableFrame(tab, fg_color="transparent")
        container.pack(fill="both", expand=True, padx=10, pady=10)
        
        # CPU Section
        self.create_metric_section(container, "💻 CPU Usage", "cpu")
        
        # Memory Section
        self.create_metric_section(container, "🧠 Memory Usage", "mem")
        
        # Disk Section
        self.create_metric_section(container, "💾 Disk Usage", "disk")
        
        # Network Section (Info only)
        net_frame = ctk.CTkFrame(container, corner_radius=10)
        net_frame.pack(fill="x", padx=10, pady=10)
        
        net_title = ctk.CTkLabel(
            net_frame,
            text="🌐 Network Statistics",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        net_title.pack(pady=(15, 5))
        
        self.net_label = ctk.CTkLabel(
            net_frame,
            text="",
            font=ctk.CTkFont(size=13),
            text_color="lightblue"
        )
        self.net_label.pack(pady=(5, 15))
        
        # System Info
        info_frame = ctk.CTkFrame(container, corner_radius=10)
        info_frame.pack(fill="x", padx=10, pady=10)
        
        info_title = ctk.CTkLabel(
            info_frame,
            text="ℹ️ System Information",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        info_title.pack(pady=(15, 5))
        
        self.boot_label = ctk.CTkLabel(
            info_frame,
            text="",
            font=ctk.CTkFont(size=12),
            text_color="gray"
        )
        self.boot_label.pack(pady=(5, 15))
    
    def create_metric_section(self, parent, title, attr_prefix):
        """Create a metric section with progress bar."""
        frame = ctk.CTkFrame(parent, corner_radius=10)
        frame.pack(fill="x", padx=10, pady=10)
        
        # Title
        title_label = ctk.CTkLabel(
            frame,
            text=title,
            font=ctk.CTkFont(size=16, weight="bold")
        )
        title_label.pack(pady=(15, 10), anchor="w", padx=20)
        
        # Progress container
        progress_frame = ctk.CTkFrame(frame, fg_color="transparent")
        progress_frame.pack(fill="x", padx=20, pady=(0, 10))
        
        # Value label
        value_label = ctk.CTkLabel(
            progress_frame,
            text="0%",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        value_label.pack(side="left", padx=(0, 20))
        
        # Progress bar
        progress_bar = ctk.CTkProgressBar(progress_frame, width=400, height=20)
        progress_bar.set(0)
        progress_bar.pack(side="left", fill="x", expand=True)
        
        # Detail label
        detail_label = ctk.CTkLabel(
            frame,
            text="",
            font=ctk.CTkFont(size=12),
            text_color="gray"
        )
        detail_label.pack(pady=(0, 15), anchor="w", padx=20)
        
        # Store references
        setattr(self, f"{attr_prefix}_value", value_label)
        setattr(self, f"{attr_prefix}_progress", progress_bar)
        setattr(self, f"{attr_prefix}_detail", detail_label)
    
    def update_system_monitor(self):
        """Update system monitor data."""
        try:
            # CPU
            cpu = logic.get_cpu_usage()
            self.cpu_value.configure(text=f"{cpu:.1f}%")
            self.cpu_progress.set(cpu / 100)
            self.cpu_detail.configure(text="Real-time CPU utilization")
            
            # Set color based on usage
            if cpu > 80:
                self.cpu_progress.configure(progress_color="#FF4444")
            elif cpu > 60:
                self.cpu_progress.configure(progress_color="#FFA500")
            else:
                self.cpu_progress.configure(progress_color="#00AA00")
            
            # Memory
            mem = logic.get_memory_usage()
            self.mem_value.configure(text=f"{mem['percent']:.1f}%")
            self.mem_progress.set(mem['percent'] / 100)
            self.mem_detail.configure(
                text=f"Using {mem['used']:.1f} GB of {mem['total']:.1f} GB"
            )
            
            if mem['percent'] > 80:
                self.mem_progress.configure(progress_color="#FF4444")
            elif mem['percent'] > 60:
                self.mem_progress.configure(progress_color="#FFA500")
            else:
                self.mem_progress.configure(progress_color="#00AA00")
            
            # Disk
            disk = logic.get_disk_usage()
            self.disk_value.configure(text=f"{disk['percent']:.1f}%")
            self.disk_progress.set(disk['percent'] / 100)
            self.disk_detail.configure(
                text=f"{disk['used']:.1f} GB used, {disk['free']:.1f} GB free of {disk['total']:.1f} GB"
            )
            
            if disk['percent'] > 90:
                self.disk_progress.configure(progress_color="#FF4444")
            elif disk['percent'] > 75:
                self.disk_progress.configure(progress_color="#FFA500")
            else:
                self.disk_progress.configure(progress_color="#00AA00")
            
            # Network
            net = logic.get_network_stats()
            self.net_label.configure(
                text=f"↑ Sent: {net['sent']:.2f} MB  |  ↓ Received: {net['received']:.2f} MB"
            )
            
            # Boot time
            boot = logic.get_boot_time()
            self.boot_label.configure(text=f"System Boot Time: {boot}")
            
        except Exception as e:
            print(f"Error updating system monitor: {e}")
        
        # Schedule next update
        self.after(1000, self.update_system_monitor)
    
    # ==================== PROCESS MANAGER TAB ====================
    
    def init_process_manager_tab(self):
        """Initialize the Process Manager tab."""
        tab = self.tabview.tab("Process Manager")
        
        # Top controls
        control_frame = ctk.CTkFrame(tab, fg_color="transparent")
        control_frame.pack(fill="x", padx=10, pady=10)
        
        # Search
        self.search_var = ctk.StringVar()
        self.search_var.trace('w', self.filter_processes)
        
        search_label = ctk.CTkLabel(control_frame, text="🔍 Search:", font=ctk.CTkFont(size=13))
        search_label.pack(side="left", padx=(5, 5))
        
        self.search_entry = ctk.CTkEntry(
            control_frame,
            textvariable=self.search_var,
            placeholder_text="Search by process name or PID...",
            width=300
        )
        self.search_entry.pack(side="left", padx=5)
        
        # Process count
        self.process_count_label = ctk.CTkLabel(
            control_frame,
            text="Processes: 0",
            font=ctk.CTkFont(size=12),
            text_color="gray"
        )
        self.process_count_label.pack(side="left", padx=20)
        
        # Buttons
        refresh_btn = ctk.CTkButton(
            control_frame,
            text="🔄 Refresh",
            command=self.manual_refresh,
            width=100,
            fg_color="#2E7D32",
            hover_color="#1B5E20"
        )
        refresh_btn.pack(side="right", padx=5)
        
        kill_btn = ctk.CTkButton(
            control_frame,
            text="⚠️ Force Kill",
            command=self.kill_selected,
            width=100,
            fg_color="#C62828",
            hover_color="#8E0000"
        )
        kill_btn.pack(side="right", padx=5)
        
        terminate_btn = ctk.CTkButton(
            control_frame,
            text="🛑 Terminate",
            command=self.terminate_selected,
            width=100,
            fg_color="#D84315",
            hover_color="#BF360C"
        )
        terminate_btn.pack(side="right", padx=5)
        
        # Process list frame
        list_frame = ctk.CTkFrame(tab)
        list_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        
        # Headers
        header_frame = ctk.CTkFrame(list_frame, fg_color="#1a1a1a", height=40)
        header_frame.pack(fill="x", padx=2, pady=2)
        header_frame.pack_propagate(False)
        
        headers = [("PID", 80), ("Process Name", 300), ("Memory", 120), ("CPU %", 80)]
        for text, width in headers:
            label = ctk.CTkLabel(
                header_frame,
                text=text,
                font=ctk.CTkFont(size=12, weight="bold"),
                width=width
            )
            label.pack(side="left", padx=5)
        
        # Scrollable process list
        self.process_frame = ctk.CTkScrollableFrame(list_frame, fg_color="transparent")
        self.process_frame.pack(fill="both", expand=True, padx=2, pady=2)
        
        self.process_widgets = []
        self.selected_process = None
    
    def update_process_list(self):
        """Update the process list."""
        try:
            self.all_processes = logic.get_processes()
            self.filter_processes()
        except Exception as e:
            print(f"Error updating process list: {e}")
        
        # Schedule next update
        self.after(3000, self.update_process_list)
    
    def filter_processes(self, *args):
        """Filter processes based on search term."""
        search_term = self.search_var.get().lower()
        
        # Clear current widgets
        for widget in self.process_widgets:
            widget.destroy()
        self.process_widgets.clear()
        
        # Filter processes
        filtered = [p for p in self.all_processes 
                   if search_term in p['name'].lower() or search_term in str(p['pid'])]
        
        # Update count
        self.process_count_label.configure(text=f"Processes: {len(filtered)}")
        
        # Display filtered processes
        for proc in filtered[:100]:  # Limit to 100 for performance
            self.create_process_row(proc)
    
    def create_process_row(self, proc):
        """Create a row for a process."""
        row_frame = ctk.CTkFrame(self.process_frame, fg_color="#2b2b2b", corner_radius=5)
        row_frame.pack(fill="x", pady=2, padx=2)
        
        # Make clickable
        row_frame.bind("<Button-1>", lambda e, p=proc: self.select_process(p, row_frame))
        
        # PID
        pid_label = ctk.CTkLabel(row_frame, text=str(proc['pid']), width=80)
        pid_label.pack(side="left", padx=5)
        pid_label.bind("<Button-1>", lambda e, p=proc: self.select_process(p, row_frame))
        
        # Name
        name_label = ctk.CTkLabel(row_frame, text=proc['name'][:40], width=300, anchor="w")
        name_label.pack(side="left", padx=5)
        name_label.bind("<Button-1>", lambda e, p=proc: self.select_process(p, row_frame))
        
        # Memory
        mem_label = ctk.CTkLabel(row_frame, text=proc['memory'], width=120)
        mem_label.pack(side="left", padx=5)
        mem_label.bind("<Button-1>", lambda e, p=proc: self.select_process(p, row_frame))
        
        # CPU
        cpu_label = ctk.CTkLabel(row_frame, text=f"{proc['cpu']:.1f}%", width=80)
        cpu_label.pack(side="left", padx=5)
        cpu_label.bind("<Button-1>", lambda e, p=proc: self.select_process(p, row_frame))
        
        self.process_widgets.append(row_frame)
    
    def select_process(self, proc, frame):
        """Select a process."""
        # Deselect previous
        if self.selected_process and hasattr(self, 'selected_frame'):
            self.selected_frame.configure(fg_color="#2b2b2b")
        
        # Select new
        self.selected_process = proc
        self.selected_frame = frame
        frame.configure(fg_color="#1565C0")
    
    def terminate_selected(self):
        """Terminate the selected process."""
        if not self.selected_process:
            messagebox.showwarning("No Selection", "Please select a process first!")
            return
        
        pid = self.selected_process['pid']
        name = self.selected_process['name']
        
        if messagebox.askyesno("Confirm", f"Terminate process '{name}' (PID: {pid})?"):
            success, message = logic.terminate_process(pid)
            if success:
                messagebox.showinfo("Success", message)
                self.manual_refresh()
            else:
                messagebox.showerror("Error", message)
    
    def kill_selected(self):
        """Force kill the selected process."""
        if not self.selected_process:
            messagebox.showwarning("No Selection", "Please select a process first!")
            return
        
        pid = self.selected_process['pid']
        name = self.selected_process['name']
        
        if messagebox.askyesno("Confirm Force Kill", 
                               f"Force kill process '{name}' (PID: {pid})?\n\nThis may cause data loss!"):
            success, message = logic.kill_process(pid)
            if success:
                messagebox.showinfo("Success", message)
                self.manual_refresh()
            else:
                messagebox.showerror("Error", message)
    
    def manual_refresh(self):
        """Manually refresh the process list."""
        self.all_processes = logic.get_processes()
        self.filter_processes()

if __name__ == "__main__":
    app = SystemManagerApp()
    app.mainloop()