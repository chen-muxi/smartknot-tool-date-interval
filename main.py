from modules.interval import days

def run(inputs, context):
    return {"result": days(inputs["first"], inputs["second"])}
