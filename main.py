from pathlib import Path

bus_line = "I saw you waving beside the puddle, but my driver was chasing the schedule, the toddler up front was drumming my stop bell, and braking then would have baptized you anyway."
bus_target = Path("/output/entry.txt")
bus_target.parent.mkdir(parents=True, exist_ok=True)
bus_target.write_text(bus_line.strip())
