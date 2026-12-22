import sys,os,runpy,bpy
P,blend,out=sys.argv[1:4]; sys.path.insert(0,P); bpy.ops.wm.open_mainfile(filepath=blend); sys.argv=['lightonchar_pass.py','--']
runpy.run_path(P+'/lightonchar_pass.py',run_name='__main__'); bpy.ops.wm.save_as_mainfile(filepath=out); print('LOC_SAVED')
