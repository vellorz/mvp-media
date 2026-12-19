# PRE-REGISTERED (written before classifying any bank sound): bank category -> definition class, and the classifier.
CLASSES = ['whoosh/swish', 'impact/thud', 'pop/click', 'riser/sweep', 'bell/ding', 'foley', 'voice/crowd', 'ambience', 'other']
CAT2CLASS = {
 'whoosh_big': 'whoosh/swish', 'whoosh_fast': 'whoosh/swish', 'pro_whoosh_big': 'whoosh/swish', 'swish': 'whoosh/swish',
 'swipe': 'whoosh/swish', 'fit/whoosh.short': 'whoosh/swish',
 'impact': 'impact/thud', 'pro_impact': 'impact/thud', 'cut_hit': 'impact/thud', 'sub_drop': 'impact/thud',
 'pro_sub_drop': 'impact/thud',
 'click': 'pop/click', 'pro_click': 'pop/click', 'pop': 'pop/click', 'pro_pop': 'pop/click', 'pro_pop_in': 'pop/click',
 'ui_pop': 'pop/click', 'hover_tick': 'pop/click', 'pro_hover_tick': 'pop/click', 'toggle': 'pop/click', 'drip': 'pop/click',
 'shutter': 'pop/click', 'fit/click': 'pop/click', 'fit/pop': 'pop/click', 'fit/snap': 'pop/click',
 'riser': 'riser/sweep', 'pro_riser': 'riser/sweep', 'downlifter': 'riser/sweep', 'reverse_swell': 'riser/sweep',
 'pro_zip': 'riser/sweep',
 'mallet': 'bell/ding', 'notify': 'bell/ding', 'pro_notify': 'bell/ding', 'pluck': 'bell/ding', 'shimmer': 'bell/ding',
 'pro_shimmer': 'bell/ding', 'fit/bell': 'bell/ding',
 'knock': 'foley', 'tap': 'foley', 'pro_tap': 'foley', 'typing_key': 'foley', 'pro_typing_key': 'foley',
 'pro_typing_run': 'foley', 'fit/key': 'foley', 'fit/key.space': 'foley', 'fit/land.light': 'foley', 'fit/tick': 'foley',
 'fit/hit': 'foley',
 'glitch': 'other', 'pro_glitch': 'other', 'logo_sting': 'other', 'pro_logo_sting': 'other',
}
# The bank has no voice/crowd and no ambience sounds: those two classes cannot be tested on it.
PROMPTS = {
 'whoosh/swish': ['a fast whoosh', 'a short swish', 'a swoosh passing by'],
 'impact/thud': ['a punchy impact hit', 'a heavy thud', 'a deep cinematic boom', 'a sub bass drop'],
 'pop/click': ['a short pop', 'a crisp interface click', 'a bubble pop'],
 'riser/sweep': ['a rising riser sweep', 'a reverse cymbal swell', 'a falling downlifter sweep', 'a tonal pitch sweep'],
 'bell/ding': ['a notification ding', 'a small bell', 'a glockenspiel note'],
 'foley': ['a finger tapping on a table', 'a single mechanical keyboard key press', 'a wooden knock'],
 'voice/crowd': ['a crowd cheering', 'a person speaking', 'people shouting'],
 'ambience': ['room tone ambience', 'wind blowing', 'city street ambience'],
 'other': ['a digital glitch stutter', 'a logo sting', 'a laser zap'],
}
# classifier: class score = max calibrated CLAP z over its phrases on the trimmed sound; class = argmax.

def bank_class(sound_id):
    parts = sound_id.split('/')
    if parts[0] == 'fit':
        return CAT2CLASS.get('fit/' + parts[1])
    return CAT2CLASS.get(parts[0])
