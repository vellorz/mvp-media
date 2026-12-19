# pipe.sh VID  : after frame logs are merged (joins.verified.csv exists)
v=$1; S=/mnt/project-files/modern-vista-social/research/rick-style-spec; N=$S/new-analysis-2/$v; O=/root/work/out/$v; cd /root/work
python3 tools/pacing.py src/$v.mp4 $N/joins.verified.csv $S/transcripts/txt/$v.words.tsv $N/ --label $v > $N/pacing_print.txt 2>&1
python3 - <<PY
import soundfile as sf, numpy as np
o,sr=sf.read('$O/stems/original.wav',always_2d=True); vo,_=sf.read('$O/stems/vocals.wav',always_2d=True); n=min(len(o),len(vo)); sf.write('$O/stems/nonvocal.wav',o[:n]-vo[:n],sr)
PY
mkdir -p $N/audio_nonvocal $N/audio_musiconly
python3 tools/audio.py $v $O/stems/original.wav $O/stems/vocals.wav $O/stems/nonvocal.wav $N/pacing.json $N/audio_nonvocal/ > $N/audio_nonvocal/print.txt 2>&1
python3 tools/audio.py $v $O/stems/original.wav $O/stems/vocals.wav $O/stems/music.wav $N/pacing.json $N/audio_musiconly/ --sfx $O/stems/effects.wav > $N/audio_musiconly/print.txt 2>&1
python3 tools/sfxA.py $O/stems/nonvocal.wav $N/sfxA_nonvocal.json; python3 tools/sfxB.py $O/stems/nonvocal.wav $N/sfxB_nonvocal.json
python3 tools/sfxA.py $O/stems/effects.wav $N/sfxA_effects.json; python3 tools/sfxB.py $O/stems/effects.wav $N/sfxB_effects.json
for t in A B; do python3 tools/camstats.py $v/cam$t.csv $N/joins.verified.csv $N/camstats$t.json; done
python3 tools/cam_agree.py $N/camstatsA.json $N/camstatsB.json $N/cam_agreement.json
cp $v/camA.csv $v/camB.csv $v/metrics.csv $N/ 2>/dev/null
mkdir -p $N/rea-video && cp -r $O/VIDEO.md $O/report.md $O/packaging $O/audio.png $O/storyboard.jpg $N/rea-video/ 2>/dev/null
echo PIPE_DONE $v
