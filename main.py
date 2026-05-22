from supabase import create_client

url = "https://fqwizhgdhqgfhfbbdqdm.supabase.co"
key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImZxd2l6aGdkaHFnZmhmYmJkcWRtIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzUwNTUwODAsImV4cCI6MjA5MDYzMTA4MH0.don_Jl6fBtUOTalCDHKdODJ8YYMp4wpZ2LXdny8NwqU"

supabase = create_client(url, key)

def classify(text):
    text = text.lower()

    if "transport" in text:
        return "S3"

    return "UNKNOWN"

def get_data(code):
    return supabase.table("scenarios").select("*").eq("scenario_code", code).execute().data

user = input("Enter: ")

code = classify(user)

if code == "UNKNOWN":
    print("Not found")
else:
    print(get_data(code))