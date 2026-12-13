#!/bin/bash
# renders the next N incomplete segments (default 2), then the post step when all are done
S=/tmp/claude-0/-home-user-Momentum/289a6395-15a7-5878-b3bf-7c4a5da09de0/scratchpad
R=/home/user/cocajolaoffical/town-story-engine
C=bounce/clips/${CLIP:-shadow}
cd $R; export PATH=$S/blender_shim:$PATH
OPTS="--res 720x1280 --samples 12 --jobs 1 --no-captions --music-db 200"
N=${1:-2}; done_n=0; left=0
NSEG=$($S/venv/bin/python -c "import sys; sys.path.insert(0,'bounce/tools'); import plan_story; print(len(plan_story.Plan('$C').segments()))")
for i in $(seq 0 $((NSEG-1))); do
  want=$($S/venv/bin/python -c "
import sys; sys.path.insert(0,'bounce/tools'); import plan_story
s=plan_story.Plan('$C').segments()[$i]; a,b=plan_story.frames_of(s[1],s[2]); print(b-a)")
  have=$(ls $C/segs/$i/frames 2>/dev/null | wc -l)
  [ "$have" -ge "$want" ] && continue
  if [ $done_n -ge $N ]; then left=$((left+1)); continue; fi
  $S/venv/bin/python bounce/tools/story_render.py $C $OPTS --segs $i 2>&1 | grep -E "^segment $i " | head -1
  echo "seg $i $(date -u +%H:%M) $(ls $C/segs/$i/frames 2>/dev/null | wc -l)/$want"
  done_n=$((done_n+1))
  [ $(ls $C/segs/$i/frames 2>/dev/null | wc -l) -ge "$want" ] || left=$((left+1))
done
if [ $left -eq 0 ]; then
  $S/venv/bin/python bounce/tools/story_render.py $C $OPTS --only-post 2>&1 | tail -2
  echo RENDER_FINISHED
else
  echo "LEFT $left"
fi
