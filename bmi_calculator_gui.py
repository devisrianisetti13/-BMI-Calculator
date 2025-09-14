#!/usr/bin/env python3
"""
BMI Calculator - Graphical User Interface
An advanced GUI BMI calculator with data storage, historical tracking, and visualization.
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import pandas as pd
from typing import Dict, List, Optional, Tuple


class BMIDataManager:
    """Manages BMI data storage and retrieval."""
    
    def __init__(self, data_file: str = "bmi_data.json"):
        self.data_file = data_file
        self.data = self.load_data()
    
    def load_data(self) -> Dict:
        """Load BMI data from JSON file."""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return {"users": {}}
        return {"users": {}}
    
    def save_data(self) -> None:
        """Save BMI data to JSON file."""
        try:
            with open(self.data_file, 'w') as f:
                json.dump(self.data, f, indent=2)
        except IOError as e:
            messagebox.showerror("Error", f"Failed to save data: {e}")
    
    def add_bmi_record(self, username: str, weight: float, height: float, bmi: float, category: str) -> None:
        """Add a new BMI record for a user."""
        if username not in self.data["users"]:
            self.data["users"][username] = []
        
        record = {
            "timestamp": datetime.now().isoformat(),
            "weight": weight,
            "height": height,
            "bmi": bmi,
            "category": category
        }
        
        self.data["users"][username].append(record)
        self.save_data()
    
    def get_user_records(self, username: str) -> List[Dict]:
        """Get all BMI records for a specific user."""
        return self.data["users"].get(username, [])
    
    def get_all_users(self) -> List[str]:
        """Get list of all users."""
        return list(self.data["users"].keys())


class BMICalculatorGUI:
    """Main GUI application for BMI calculator."""
    
    BMI_CATEGORIES = {
        "Underweight": (0, 18.5),
        "Normal weight": (18.5, 25),
        "Overweight": (25, 30),
        "Obese": (30, float('inf'))
    }
    
    def __init__(self, root):
        self.root = root
        self.root.title("BMI Calculator - Advanced")
        self.root.geometry("800x600")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize data manager
        self.data_manager = BMIDataManager()
        
        # Current user
        self.current_user = tk.StringVar()
        
        # Create main notebook for tabs
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create tabs
        self.create_calculator_tab()
        self.create_history_tab()
        self.create_analysis_tab()
        self.create_settings_tab()
        
        # Set default user
        self.current_user.set("Default User")
    
    def create_calculator_tab(self):
        """Create the main BMI calculator tab."""
        calc_frame = ttk.Frame(self.notebook)
        self.notebook.add(calc_frame, text="BMI Calculator")
        
        # Title
        title_label = tk.Label(calc_frame, text="BMI Calculator", 
                              font=('Arial', 16, 'bold'), bg='#f0f0f0')
        title_label.pack(pady=10)
        
        # User selection
        user_frame = tk.Frame(calc_frame, bg='#f0f0f0')
        user_frame.pack(pady=5)
        
        tk.Label(user_frame, text="User:", font=('Arial', 10), bg='#f0f0f0').pack(side='left')
        user_entry = tk.Entry(user_frame, textvariable=self.current_user, width=20)
        user_entry.pack(side='left', padx=5)
        
        # Input frame
        input_frame = tk.Frame(calc_frame, bg='#f0f0f0')
        input_frame.pack(pady=20)
        
        # Weight input
        weight_frame = tk.Frame(input_frame, bg='#f0f0f0')
        weight_frame.pack(pady=5)
        tk.Label(weight_frame, text="Weight (kg):", font=('Arial', 12), bg='#f0f0f0').pack(side='left')
        self.weight_var = tk.StringVar()
        weight_entry = tk.Entry(weight_frame, textvariable=self.weight_var, width=15, font=('Arial', 12))
        weight_entry.pack(side='left', padx=10)
        
        # Height input
        height_frame = tk.Frame(input_frame, bg='#f0f0f0')
        height_frame.pack(pady=5)
        tk.Label(height_frame, text="Height (m):", font=('Arial', 12), bg='#f0f0f0').pack(side='left')
        self.height_var = tk.StringVar()
        height_entry = tk.Entry(height_frame, textvariable=self.height_var, width=15, font=('Arial', 12))
        height_entry.pack(side='left', padx=10)
        
        # Calculate button
        calc_button = tk.Button(calc_frame, text="Calculate BMI", 
                               command=self.calculate_bmi, 
                               bg='#4CAF50', fg='white', 
                               font=('Arial', 12, 'bold'),
                               padx=20, pady=10)
        calc_button.pack(pady=20)
        
        # Result frame
        self.result_frame = tk.Frame(calc_frame, bg='#e8f5e8', relief='raised', bd=2)
        self.result_frame.pack(pady=10, padx=20, fill='x')
        
        # Result labels
        self.bmi_label = tk.Label(self.result_frame, text="", font=('Arial', 14, 'bold'), bg='#e8f5e8')
        self.bmi_label.pack(pady=5)
        
        self.category_label = tk.Label(self.result_frame, text="", font=('Arial', 12), bg='#e8f5e8')
        self.category_label.pack(pady=5)
        
        self.advice_label = tk.Label(self.result_frame, text="", font=('Arial', 10), bg='#e8f5e8', wraplength=400)
        self.advice_label.pack(pady=5)
    
    def create_history_tab(self):
        """Create the history viewing tab."""
        hist_frame = ttk.Frame(self.notebook)
        self.notebook.add(hist_frame, text="History")
        
        # Title
        title_label = tk.Label(hist_frame, text="BMI History", 
                              font=('Arial', 16, 'bold'), bg='#f0f0f0')
        title_label.pack(pady=10)
        
        # User selection for history
        user_hist_frame = tk.Frame(hist_frame, bg='#f0f0f0')
        user_hist_frame.pack(pady=5)
        
        tk.Label(user_hist_frame, text="Select User:", font=('Arial', 10), bg='#f0f0f0').pack(side='left')
        self.hist_user_var = tk.StringVar()
        self.hist_user_combo = ttk.Combobox(user_hist_frame, textvariable=self.hist_user_var, width=20)
        self.hist_user_combo.pack(side='left', padx=5)
        self.hist_user_combo.bind('<<ComboboxSelected>>', self.load_user_history)
        
        refresh_button = tk.Button(user_hist_frame, text="Refresh", 
                                  command=self.refresh_user_list, bg='#2196F3', fg='white')
        refresh_button.pack(side='left', padx=5)
        
        # History treeview
        columns = ('Date', 'Weight', 'Height', 'BMI', 'Category')
        self.history_tree = ttk.Treeview(hist_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.history_tree.heading(col, text=col)
            self.history_tree.column(col, width=120)
        
        # Scrollbar for treeview
        scrollbar = ttk.Scrollbar(hist_frame, orient='vertical', command=self.history_tree.yview)
        self.history_tree.configure(yscrollcommand=scrollbar.set)
        
        self.history_tree.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        scrollbar.pack(side='right', fill='y', pady=10)
        
        # Load initial data
        self.refresh_user_list()
    
    def create_analysis_tab(self):
        """Create the analysis and visualization tab."""
        analysis_frame = ttk.Frame(self.notebook)
        self.notebook.add(analysis_frame, text="Analysis")
        
        # Title
        title_label = tk.Label(analysis_frame, text="BMI Trend Analysis", 
                              font=('Arial', 16, 'bold'), bg='#f0f0f0')
        title_label.pack(pady=10)
        
        # User selection for analysis
        user_analysis_frame = tk.Frame(analysis_frame, bg='#f0f0f0')
        user_analysis_frame.pack(pady=5)
        
        tk.Label(user_analysis_frame, text="Select User:", font=('Arial', 10), bg='#f0f0f0').pack(side='left')
        self.analysis_user_var = tk.StringVar()
        self.analysis_user_combo = ttk.Combobox(user_analysis_frame, textvariable=self.analysis_user_var, width=20)
        self.analysis_user_combo.pack(side='left', padx=5)
        
        plot_button = tk.Button(user_analysis_frame, text="Generate Plot", 
                               command=self.generate_plot, bg='#FF9800', fg='white')
        plot_button.pack(side='left', padx=5)
        
        # Matplotlib figure
        self.fig, self.ax = plt.subplots(figsize=(8, 4))
        self.canvas = FigureCanvasTkAgg(self.fig, analysis_frame)
        self.canvas.get_tk_widget().pack(fill='both', expand=True, padx=10, pady=10)
        
        # Load initial data
        self.refresh_analysis_user_list()
    
    def create_settings_tab(self):
        """Create the settings tab."""
        settings_frame = ttk.Frame(self.notebook)
        self.notebook.add(settings_frame, text="Settings")
        
        # Title
        title_label = tk.Label(settings_frame, text="Settings", 
                              font=('Arial', 16, 'bold'), bg='#f0f0f0')
        title_label.pack(pady=10)
        
        # Data management
        data_frame = tk.LabelFrame(settings_frame, text="Data Management", 
                                  font=('Arial', 12, 'bold'), bg='#f0f0f0')
        data_frame.pack(pady=20, padx=20, fill='x')
        
        export_button = tk.Button(data_frame, text="Export Data", 
                                 command=self.export_data, bg='#4CAF50', fg='white')
        export_button.pack(pady=5)
        
        import_button = tk.Button(data_frame, text="Import Data", 
                                 command=self.import_data, bg='#2196F3', fg='white')
        import_button.pack(pady=5)
        
        clear_button = tk.Button(data_frame, text="Clear All Data", 
                                command=self.clear_all_data, bg='#f44336', fg='white')
        clear_button.pack(pady=5)
        
        # About section
        about_frame = tk.LabelFrame(settings_frame, text="About", 
                                   font=('Arial', 12, 'bold'), bg='#f0f0f0')
        about_frame.pack(pady=20, padx=20, fill='x')
        
        about_text = """
BMI Calculator - Advanced Version

Features:
• BMI calculation with validation
• Multi-user data storage
• Historical data tracking
• Trend analysis with graphs
• Data import/export

BMI Categories:
• Underweight: < 18.5
• Normal weight: 18.5 - 24.9
• Overweight: 25 - 29.9
• Obese: ≥ 30
        """
        
        about_label = tk.Label(about_frame, text=about_text, 
                              font=('Arial', 10), bg='#f0f0f0', justify='left')
        about_label.pack(pady=10)
    
    def calculate_bmi(self):
        """Calculate BMI and display result."""
        try:
            weight = float(self.weight_var.get())
            height = float(self.height_var.get())
            
            if weight <= 0 or height <= 0:
                messagebox.showerror("Error", "Weight and height must be positive values!")
                return
            
            if weight > 1000 or height > 3:
                messagebox.showerror("Error", "Please enter realistic values!")
                return
            
            # Calculate BMI
            bmi = round(weight / (height ** 2), 2)
            
            # Categorize BMI
            category = self.categorize_bmi(bmi)
            
            # Display result
            self.bmi_label.config(text=f"BMI: {bmi}")
            self.category_label.config(text=f"Category: {category}")
            
            # Health advice
            advice = self.get_health_advice(category)
            self.advice_label.config(text=advice)
            
            # Save to data
            username = self.current_user.get().strip()
            if username:
                self.data_manager.add_bmi_record(username, weight, height, bmi, category)
                self.refresh_user_list()
                messagebox.showinfo("Success", "BMI record saved successfully!")
            
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers for weight and height!")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {e}")
    
    def categorize_bmi(self, bmi: float) -> str:
        """Categorize BMI into health categories."""
        for category, (min_bmi, max_bmi) in self.BMI_CATEGORIES.items():
            if min_bmi <= bmi < max_bmi:
                return category
        return "Invalid BMI"
    
    def get_health_advice(self, category: str) -> str:
        """Get health advice based on BMI category."""
        advice_map = {
            "Underweight": "Consider consulting a healthcare provider about healthy weight gain.",
            "Normal weight": "Great! You're in a healthy weight range. Keep it up!",
            "Overweight": "Consider lifestyle changes to maintain a healthy weight.",
            "Obese": "Consider consulting a healthcare provider for weight management guidance."
        }
        return advice_map.get(category, "")
    
    def refresh_user_list(self):
        """Refresh the user list in comboboxes."""
        users = self.data_manager.get_all_users()
        if not users:
            users = ["Default User"]
        
        self.hist_user_combo['values'] = users
        self.analysis_user_combo['values'] = users
        
        if users and not self.hist_user_var.get():
            self.hist_user_var.set(users[0])
        if users and not self.analysis_user_var.get():
            self.analysis_user_var.set(users[0])
    
    def refresh_analysis_user_list(self):
        """Refresh the analysis user list."""
        self.refresh_user_list()
    
    def load_user_history(self, event=None):
        """Load history for selected user."""
        username = self.hist_user_var.get()
        if not username:
            return
        
        # Clear existing items
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)
        
        # Load user records
        records = self.data_manager.get_user_records(username)
        
        for record in reversed(records):  # Show newest first
            date_str = datetime.fromisoformat(record['timestamp']).strftime('%Y-%m-%d %H:%M')
            self.history_tree.insert('', 'end', values=(
                date_str,
                f"{record['weight']} kg",
                f"{record['height']} m",
                record['bmi'],
                record['category']
            ))
    
    def generate_plot(self):
        """Generate BMI trend plot for selected user."""
        username = self.analysis_user_var.get()
        if not username:
            messagebox.showerror("Error", "Please select a user!")
            return
        
        records = self.data_manager.get_user_records(username)
        if len(records) < 2:
            messagebox.showinfo("Info", "Need at least 2 records to generate a trend plot!")
            return
        
        # Prepare data
        dates = [datetime.fromisoformat(record['timestamp']) for record in records]
        bmis = [record['bmi'] for record in records]
        weights = [record['weight'] for record in records]
        
        # Clear previous plot
        self.ax.clear()
        
        # Create subplots
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
        
        # BMI trend
        ax1.plot(dates, bmis, marker='o', linewidth=2, markersize=6, color='blue')
        ax1.set_title(f'BMI Trend for {username}', fontsize=14, fontweight='bold')
        ax1.set_ylabel('BMI', fontsize=12)
        ax1.grid(True, alpha=0.3)
        
        # Add BMI category lines
        ax1.axhline(y=18.5, color='green', linestyle='--', alpha=0.7, label='Underweight/Normal')
        ax1.axhline(y=25, color='orange', linestyle='--', alpha=0.7, label='Normal/Overweight')
        ax1.axhline(y=30, color='red', linestyle='--', alpha=0.7, label='Overweight/Obese')
        ax1.legend()
        
        # Weight trend
        ax2.plot(dates, weights, marker='s', linewidth=2, markersize=6, color='green')
        ax2.set_title(f'Weight Trend for {username}', fontsize=14, fontweight='bold')
        ax2.set_ylabel('Weight (kg)', fontsize=12)
        ax2.set_xlabel('Date', fontsize=12)
        ax2.grid(True, alpha=0.3)
        
        # Format dates
        for ax in [ax1, ax2]:
            ax.tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        
        # Update canvas
        self.canvas.figure = fig
        self.canvas.draw()
    
    def export_data(self):
        """Export data to CSV file."""
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                all_data = []
                for username, records in self.data_manager.data["users"].items():
                    for record in records:
                        all_data.append({
                            'User': username,
                            'Date': datetime.fromisoformat(record['timestamp']).strftime('%Y-%m-%d %H:%M'),
                            'Weight': record['weight'],
                            'Height': record['height'],
                            'BMI': record['bmi'],
                            'Category': record['category']
                        })
                
                df = pd.DataFrame(all_data)
                df.to_csv(filename, index=False)
                messagebox.showinfo("Success", f"Data exported to {filename}")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to export data: {e}")
    
    def import_data(self):
        """Import data from CSV file."""
        filename = filedialog.askopenfilename(
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                df = pd.read_csv(filename)
                required_columns = ['User', 'Date', 'Weight', 'Height', 'BMI', 'Category']
                
                if not all(col in df.columns for col in required_columns):
                    messagebox.showerror("Error", "CSV file must contain all required columns!")
                    return
                
                # Clear existing data
                self.data_manager.data = {"users": {}}
                
                # Import new data
                for _, row in df.iterrows():
                    username = row['User']
                    if username not in self.data_manager.data["users"]:
                        self.data_manager.data["users"][username] = []
                    
                    record = {
                        "timestamp": datetime.strptime(row['Date'], '%Y-%m-%d %H:%M').isoformat(),
                        "weight": float(row['Weight']),
                        "height": float(row['Height']),
                        "bmi": float(row['BMI']),
                        "category": row['Category']
                    }
                    
                    self.data_manager.data["users"][username].append(record)
                
                self.data_manager.save_data()
                self.refresh_user_list()
                messagebox.showinfo("Success", "Data imported successfully!")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to import data: {e}")
    
    def clear_all_data(self):
        """Clear all BMI data."""
        if messagebox.askyesno("Confirm", "Are you sure you want to clear all data? This cannot be undone!"):
            self.data_manager.data = {"users": {}}
            self.data_manager.save_data()
            self.refresh_user_list()
            messagebox.showinfo("Success", "All data cleared!")


def main():
    """Main function to start the GUI application."""
    root = tk.Tk()
    app = BMICalculatorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
