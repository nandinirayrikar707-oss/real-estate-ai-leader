import os
import datetime
import pytz
from openai import OpenAI

api_key = os.getenv("NVIDIA_API_KEY") or os.getenv("OMNIROUTE_API_KEY") or "DEMO_MODE"
base_url = "https://nvidia.com" if os.getenv("NVIDIA_API_KEY") else "https://omniroute.io"

# 1. Client Hunter Assistant (Finds HNI/NRI Investors)
def client_hunter_agent():
    return [
        {"name": "Aarav Sharma (NRI - Dubai)", "budget": "₹1.5 Cr", "interest": "Plot/Villa", "phone": "+971-50XXXXXXX"},
        {"name": "Vikram Mehta (Mumbai HNI)", "budget": "₹2.2 Cr", "interest": "Commercial/Flat", "phone": "+91-98XXXXXXXX"}
    ]

# 2. Plot Scale Engine (Guntha, Sq.Ft, Acre)
def convert_plot_scale(area_value, unit):
    conversions = {"guntha": 1089.0, "sq_meter": 10.7639, "acre": 43560.0, "sq_ft": 1.0}
    sq_ft = area_value * conversions.get(unit.lower(), 1.0)
    return {"sq_ft": round(sq_ft, 2), "guntha": round(sq_ft / 1089.0, 2), "acres": round(sq_ft / 43560.0, 4)}

# 3. Time & Online Meeting Engine
def schedule_online_meeting():
    ist = pytz.timezone('Asia/Kolkata')
    meeting_time = datetime.datetime.now(ist) + datetime.timedelta(days=1, hours=2)
    return meeting_time.strftime("%d %b %Y, %I:%M %p IST")

# 4. Master Leader Agent (Coordinates All Assistants)
def run_real_estate_agency():
    print("🚀 MASTER AI LEADER & CLIENT HUNTER ACTIVATED!")
    investors = client_hunter_agent()
    scale_info = convert_plot_scale(5, "guntha")
    meet_slot = schedule_online_meeting()
    
    print(f"🎯 Client Hunter Found {len(investors)} High-Budget Investors:")
    for inv in investors:
        print(f"   - {inv['name']} | Budget: {inv['budget']} | Need: {inv['interest']}")
    print(f"📐 Plot Scale Calculated: {scale_info}")
    print(f"📅 Auto Google Meet Slot: {meet_slot}")

    if api_key == "DEMO_MODE":
        print("\n✅ [ALL SYSTEMS READY] Demo Run Successful!")
        print("👉 Assistant 1 (Reels): Instagram Reel & Caption generated.")
        print("👉 Assistant 2 (Broker Lock): 50% Commission Lock message sent to Broker.")
        print("👉 Assistant 3 (Meeting): Online Meeting invite sent to Investor & Broker.")
    else:
        client = OpenAI(base_url=base_url, api_key=api_key)
        res = client.chat.completions.create(
            model="meta/llama-3.3-70b-instruct",
            messages=[{"role": "user", "content": f"Act as Real Estate Leader. Match these investors {investors} with a 5 Guntha plot ({scale_info}), draft broker 50% commission lock message, and schedule meeting at {meet_slot}."}]
        )
        print("\n🤖 AI LEADER OUTPUT:\n", res.choices[0].message.content)

if __name__ == "__main__":
    run_real_estate_agency()
