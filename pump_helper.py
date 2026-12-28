
faults = {
 "Noise and vibration": ("Cavitation, misalignment, worn bearing",
   "Suction valve and strainer, alignment, bearings"),
 "No water": ("Pump not primed, air leak, wrong rotation",
   "Priming, suction joints, rotation direction"),
 "Low flow": ("Blocked strainer or impeller, worn impeller, low speed",
   "Strainer, impeller, motor speed"),
 "Overheating": ("Poor lubrication, running dry, misalignment",
   "Lubricant, water supply, alignment"),
 "Leakage": ("Worn seal or gland packing, loose joint",
   "Seal, packing, joints")
}

dbutils.widgets.dropdown("fault", "No water", list(faults))
fault = dbutils.widgets.get("fault")
cause, check = faults[fault]

print("PUMP FAULT HELPER")
print("Problem:", fault)
print("Possible causes:", cause)
print("Check:", check)
print("SAFETY: Switch off and lock the power before touching the pump.")
