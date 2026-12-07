import csv
csv_file_result = "weighbridge_result.csv"
columns = ["visit_id" ,"lane_id", "entered_at", "exited_at",
           "front_plate", "rear_plate", "status"]
visit_id = 0
with open("weighbridge_farsi_input.csv", "r", encoding= "utf_8", newline="") as f, \
     open("weighbridge_result.csv", "w",encoding= "utf_8", newline="") as output_file:
            data = csv.DictReader(f)
            writer = csv.writer(output_file)

            # Write the output header once, before processing any events.
            writer.writerow(columns)

            for row in data:
                if row["event"] == "enter":
                    # Start a new visit with empty plates and reset both conflict flags.
                    current_visit = {"lane_id": row['lane_id'],
                        "entered_at": row['timestamp'],
                        "exited_at": "",
                        "front_plate": "",
                        "rear_plate": "",
                        "status": "",
                        "front_conflict": False,
                        "rear_conflict": False
                    }
                elif row["event"] == "read":
                    # Keep the first reading for each side.
                    # A different reading for the same side flags a conflict.
                    if row["camera_side"]== "front":
                        if current_visit["front_plate"] == "":
                            current_visit["front_plate"] = row["plate"]
                        elif current_visit["front_plate"] != row["plate"]:
                             current_visit["front_conflict"] = True

                    elif row["camera_side"] == "rear":
                        if current_visit["rear_plate"] == "":
                            current_visit["rear_plate"] = row["plate"]
                        elif current_visit["rear_plate"] != row["plate"]:
                            current_visit["rear_conflict"] = True

                if row["event"] == "exit":
                    current_visit["exited_at"] = row["timestamp"]

                    # A visit is complete only if both plates were read without conflicts.
                    plates_are_available = (
                    current_visit["front_plate"] != "" and
                    current_visit["rear_plate"] != ""
                    )
                    no_conflict = (
                    current_visit["front_conflict"] is False and
                    current_visit["rear_conflict"] is False
                    )
                
                    if plates_are_available and no_conflict:
                        current_visit["status"] = "complete"
                    else:
                        current_visit["status"] = "needs_review"

                    # Assign an ID and write one row when the visit ends.
                    visit_id += 1
                    current_visit["visit_id"] = visit_id
                    writer.writerow([current_visit[column] for column in columns])