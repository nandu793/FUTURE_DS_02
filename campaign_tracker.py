import pandas as pd
import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("campaign_data.csv")

# Calculate metrics
df["CTR (%)"] = (df["Clicks"] / df["Impressions"]) * 100
df["Engagement Rate (%)"] = (
    (df["Likes"] + df["Shares"] + df["Comments"]) / df["Impressions"]
) * 100
df["ROI (%)"] = ((df["Revenue"] - df["Spend"]) / df["Spend"]) * 100


# GUI setup
root = tk.Tk()
root.title("Social Media Campaign Performance Tracker")
root.geometry("600x400")

title = tk.Label(root, text="📊 Campaign Performance Dashboard",
                 font=("Arial", 16, "bold"))
title.pack(pady=10)

result_box = tk.Text(root, height=12, width=70)
result_box.pack(pady=10)


def show_summary():
    result_box.delete("1.0", tk.END)
    summary = df.groupby("Campaign")[["CTR (%)", "Engagement Rate (%)", "ROI (%)"]].mean()
    result_box.insert(tk.END, summary.round(2))


def plot_roi():
    roi_data = df.groupby("Campaign")["ROI (%)"].mean()
    roi_data.plot(kind="bar")
    plt.title("Average ROI by Campaign")
    plt.ylabel("ROI (%)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def plot_ctr():
    ctr_data = df.groupby("Campaign")["CTR (%)"].mean()
    ctr_data.plot(kind="bar")
    plt.title("Average CTR by Campaign")
    plt.ylabel("CTR (%)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


# Buttons
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

summary_btn = tk.Button(btn_frame, text="Show Campaign Summary", command=show_summary)
summary_btn.grid(row=0, column=0, padx=10)

ctr_btn = tk.Button(btn_frame, text="View CTR Chart", command=plot_ctr)
ctr_btn.grid(row=0, column=1, padx=10)

roi_btn = tk.Button(btn_frame, text="View ROI Chart", command=plot_roi)
roi_btn.grid(row=0, column=2, padx=10)

root.mainloop()
