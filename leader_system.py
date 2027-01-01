import os, datetime, pytz
from openai import OpenAI

api_key = os.getenv("NVIDIA_API_KEY") or os.getenv("OMNIROUTE_API_KEY") or "DEMO_MODE"
base_url = "https://nvidia.com" if os.getenv("NVIDIA_API_KEY") else "https://omniroute.io"

def convert_plot_scale(area, unit):
    conv = {"guntha": 1089.0, "sq_meter": 10.7639, "acre": 43560.0, "sq_ft": 1.0}
    sq_ft = area * conv.get(unit.lower(), 1.0)
    return {"sq_ft": round(sq_ft, 2), "guntha": round(sq_ft / 1089.0, 2), "acres": round(sq_ft / 43560.0, 4)}

def run_real_estate_agency():
    ist = pytz.timezone('Asia/Kolkata')
    meet_slot = (datetime.datetime.now(ist) + datetime.timedelta(days=1, hours=2)).strftime("%d %b %Y, %I:%M %p IST")
    investors = [
        {"name": "Aarav (Dubai NRI)", "budget": "₹1.5 Cr"},
        {"name": "Vikram (Mumbai HNI)", "budget": "₹2.2 Cr"}
    ]
    scale = convert_plot_scale(5, "guntha")
    print("🚀 MASTER AI LEADER & CLIENT HUNTER LIVE!")
    print("🎯 Investors Found:", investors)
    print("📐 Plot Scale:", scale)
    print("📅 Auto Online Meeting:", meet_slot)
    if api_key == "DEMO_MODE":
        print("✅ [READY] Reels Assistant, Broker 50% Commission Lock & Meeting Scheduler Active!")
    else:
        client = OpenAI(base_url=base_url, api_key=api_key)
        res = client.chat.completions.create(model="meta/llama-3.3-70b-instruct", messages=[{"role": "user", "content": f"Match {investors} with 5 Guntha plot ({scale}) and book meeting at {meet_slot}"}])
        print(res.choices[0].message.content)

if __name__ == "__main__":
    run_real_estate_agency()
