#================================ Brambleclaw Clan Records ================================
print("================================ Brambleclaw Clan Records ================================")
print("Hello! I'm Brambleclaw, and I've always wanted to look at the Clan Leader records! But now as BrambleSTAR that is possible, and i'm gonna see all the fist proper clan leaders!\n")
print("I was thinking doing Tawnypelt but I didn't cause Bramblestar/claw makes sense - your choice... ")
Clan_Record = {
    "Thunderclan": {"Name": "Thunderstar", "mates": "Violet Dawn", "KITS": "Violet Dawn	Lightning Stripe, Feather Ear, Shell Claw, Sleek Fur"},
    "Shadowclan":  {"Name": "ShadowStar" , "mates": "None",                             "KITS": "None"},
    "Riverclan": {"Name": "RiverStar", "mates": "Finch Song",      "KITS": " Moth Flight, Dust Muzzle"},
    "Windclan": {"Name": "WindStar", "mates": "Gorsestar  TO BE ",  "KITS": " Ripple Shine, Arc Shadow, Dusk Smoke"},
    "Skyclan" : {"Name" : "SkyStar", "mates": "Bright Stream, Storm, Star Flower", "KITS" : "Thunderstar, Tiny Branch, Flower Foot, Dew Petal"}
}
 
print("Original CLAN LEADER Records:")
print(Clan_Record)
 
print("")
print("Details of Thunderclan:")
print(Clan_Record.get("Thunderclan", "Not Found"))
 
print("")
print("Details of Shadowclan:")
print(Clan_Record.get("Shadowclan", "Not Found"))
 

Clan_Record["'WarriorClan'"] = {
    "Name": "Monkeystar",
    "Made up of": "Rogues and Kittypets that admired clans",
    "Mate and kits": "None  as kittypet"
}
 
print("")
print("After adding warriorclan:")
print(Clan_Record)
 

Clan_Record["Windclan"]["Name"] = "Gorsestar"
 
print("")
print("After updating Windclan's Leader:")
print(Clan_Record["Windclan"])
 

cleaned_data = {}
seen_records = []
 
for student_id, details in Clan_Record.items():
    unique_key = (details["Name"], details[ "mates"], details["KITS"])
 
    if unique_key not in seen_records:
        seen_records.append(unique_key)
        cleaned_data[student_id] = details
 
student_data = cleaned_data
 
print("")
print("After removing duplicate records:")
print(student_data)
 
print("removing Warriorclan")
removed_student = student_data.pop("'warriorclan'", "Clan not found")
 
print("")
print("Removed Clan:")
print(removed_student)
 
print("")
print("Total student records left:", len(student_data))
 
print("")
print("===== FINAL STUDENT SUBJECT RECORDS =====")
 
for student_id, details in student_data.items():
    print(student_id, ":", details)
 
print("==========================================")