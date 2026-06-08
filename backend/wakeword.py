import pvporcupine

def initialize_wakeword():

    porcupine = pvporcupine.create(
        keywords=["jarvis"]
    )

    return "Wake word system initialized"