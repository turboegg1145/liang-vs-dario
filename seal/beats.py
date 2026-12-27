"""Clock for the supplied local recording. Score starts at 149.500 s."""
FPS=30
PERIOD=60/141
ZERO=1.25
SCORE_FRAMES=3453
LENGTH=SCORE_FRAMES+21  # let the last broken link settle after the music dies away
def when(b):return ZERO+b*PERIOD
def beat(t):return (t-ZERO)/PERIOD
def frame(t):return round(t*FPS)
def tick(b):return frame(when(b))
HOLD=tick(139)
RELEASE=tick(145.5)
def film_time(i):return (HOLD if HOLD<=i<RELEASE else i)/FPS
AUDIO_IN=149.5
STAMPS=(.5,34.5,138.5,211.5,260.5)
FIFTH=tick(STAMPS[-1])
HALO=tick(264.25)
CUP=129.0
