# PRE-REGISTERED query forms (written before any known-answer scoring; not changed after seeing scores).
# Each question has two candidate forms, both with a fixed threshold:
#   form A (CLAP / earshot match): calibrated z of the phrase on the clip >= 2.0 (earshot's lower 'weak' band edge)
#   form B (AudioSet / AST): max probability over the listed classes >= 0.10
# A question is 'validated' with a form if that form is right on EVERY known item (whole item and each 10 s window).
# If both forms pass, form B (calibrated per-class probabilities) is used; if only one passes, that one.
# Alternatives (for the reported forced choice p_vs_alts) are the other questions' phrases.
CLAP_Z = 2.0
AST_P = 0.10
Q = {
 'kick':    dict(text='kick drum or snare', clap='a punchy kick drum pattern', ast=['Bass drum']),
 'snare':   dict(text='snare or clap', clap='a snare drum and hand claps', ast=['Snare drum', 'Clapping', 'Rimshot']),
 'hat':     dict(text='hi-hat or shaker', clap='crisp hi-hats', ast=['Hi-hat', 'Maraca']),
 'bass':    dict(text='sub or bass line', clap='a deep sub bass', ast=['Bass guitar', 'Double bass']),
 'pluck':   dict(text='plucked string', clap='a plucked string instrument', ast=['Plucked string instrument', 'Harp', 'Guitar', 'Banjo', 'Mandolin', 'Ukulele', 'Zither', 'Sitar']),
 'mallet':  dict(text='mallet or bell', clap='a mallet instrument such as a marimba, glockenspiel or bells', ast=['Marimba, xylophone', 'Glockenspiel', 'Vibraphone', 'Bell', 'Chime', 'Tubular bells', 'Steelpan', 'Mallet percussion']),
 'piano':   dict(text='piano or keys', clap='a piano', ast=['Piano', 'Electric piano', 'Organ', 'Harpsichord']),
 'pad':     dict(text='synth pad', clap='a warm analog synth pad', ast=['Synthesizer']),
 'lead':    dict(text='synth lead', clap='a synthesizer lead melody', ast=['Synthesizer']),
 'strings': dict(text='strings', clap='a string ensemble with violins and cellos', ast=['Bowed string instrument', 'String section', 'Violin, fiddle', 'Cello', 'Orchestra']),
 'brass':   dict(text='brass', clap='a brass section with trumpets and trombones', ast=['Brass instrument', 'Trumpet', 'Trombone', 'French horn']),
 'flute':   dict(text='woodwind or flute', clap='a flute or woodwind instrument', ast=['Wind instrument, woodwind instrument', 'Flute', 'Clarinet', 'Saxophone']),
 'eguitar': dict(text='electric guitar', clap='an electric guitar', ast=['Electric guitar']),
 'choir':   dict(text='choir or vocal pad', clap='a choir or vocal pad', ast=['Choir', 'Chant']),
}
# fix the 'kick' text label (typo guard)
Q['kick']['text'] = 'kick drum'
ORDER = list(Q)
