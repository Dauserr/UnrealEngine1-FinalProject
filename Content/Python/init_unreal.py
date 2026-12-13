import unreal

# Startup export pipeline intentionally disabled.
# Exporting map assets from the editor startup script keeps a Python reference
# to the loaded UWorld, which triggers "World Memory Leaks" when the same map
# is opened later. Use a separate commandlet for exports instead.
unreal.log("init_unreal.py: startup export disabled")
