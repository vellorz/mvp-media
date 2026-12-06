# v4 camera plan for the Reykjavik book-flood animatic. frames are global 30 fps; one segment per narration clause.
# size: subject height / frame height (1.0 = feet to head fills the frame; 1.7 = chest-up close). lens in mm. yaw in degrees off the front axis.
# Rick cuts to the SPEAKER (single subject, 60-110 % of frame height); two-shots only when the pair stands < 1.3 m apart.
# S01 (aerial over the roofs, no character) is dropped from the render; S02 now opens the film at frame 0 on the bookseller (hook = the subject of sentence 1).
PLAN = {
 'S02': {'expo': 0.9, 'range': (0, 132), 'segs': [
    {'f': (0, 52),    's': ['S02_bookseller'], 'size': 0.78, 'lens': 32, 'yaw': 10},                  # "A Reykjavik bookseller wanted"
    {'f': (53, 100),  's': ['S02_girl', 'S02_kid'], 'size': 0.62, 'lens': 32, 'yaw': -8},             # "every kid in Iceland to get"
    {'f': (101, 132), 's': ['S02_bookseller'], 'size': 1.35, 'lens': 36, 'yaw': 8},                   # "a gift on Christmas Eve,"
 ]},
 'S03': {'segs': [
    {'f': (126, 152), 's': ['S03_shopkeeper'], 'size': 0.8, 'lens': 30, 'yaw': -55, 'dz': 0.5, 'pitch': 0.5},   # "but the shops were almost bare." (bare shelves + shopkeeper over the counter)
    {'f': (153, 188), 's': ['S03_bookseller'], 'size': 0.85, 'lens': 32, 'yaw': -40},                          # the bookseller looks round the empty shop
 ]},
 'S04': {'expo': 0.5, 'segs': [
    {'f': (182, 232), 's': ['S04_customs'], 'size': 0.62, 'lens': 28, 'yaw': 22, 'dz': 0.3},           # "You see, it was the 1940s" (board on the hut)
    {'f': (233, 276), 's': ['S04_customs'], 'size': 0.95, 'lens': 32, 'yaw': -10},                      # "and strict money rules" (stamping)
    {'f': (277, 317), 's': ['S04_sailor'], 'size': 0.85, 'lens': 32, 'yaw': 10},                        # "kept most gifts from coming in."
 ]},
 'S06': {'segs': [
    {'f': (311, 346), 's': ['S06_bookseller'], 'size': 0.8, 'lens': 30, 'yaw': 8},                      # "So he held up a stack of books"
    {'f': (347, 376), 's': ['S06_guestW'], 'size': 0.85, 'lens': 30, 'yaw': -6},                        # the crowd stares
 ]},
 'S07': {'expo': 0.4, 'segs': [
    {'f': (370, 396), 's': ['S07_sailor'], 'size': 0.9, 'lens': 32, 'yaw': 0},                          # the quay crowd, before the laugh
    {'f': (397, 440), 's': ['S07_fisherman'], 'size': 0.9, 'lens': 32, 'yaw': 8},                        # "A book? For Christmas?"
    {'f': (441, 501), 's': ['S07_fisherman'], 'size': 1.25, 'lens': 36, 'yaw': -8},                      # "That's homework, not a gift."
 ]},
 'S08': {'expo': 0.5, 'segs': [
    {'f': (495, 546), 's': ['S08_bookseller'], 'size': 1.2, 'lens': 36, 'yaw': 6},                       # "But he didn't budge."
 ]},
 'S09': {'segs': [
    {'f': (540, 596), 's': ['S09_printer'], 'size': 0.9, 'lens': 30, 'yaw': 6, 'dz': 0.15},            # "Then, in 1944, a big list" (1944 calendar behind him)
    {'f': (597, 652), 's': ['S09_apprentice'], 'size': 0.9, 'lens': 32, 'yaw': -8},                      # "of the new books came out"
 ]},
 'S10': {'fstop': 8.0, 'segs': [
    {'f': (646, 696), 's': ['S10_printer'], 'size': 0.9, 'lens': 32, 'yaw': 8},                          # "The Journal of Books," (the printer tosses it at the lens)
 ]},
 'S12': {'segs': [
    {'f': (771, 800), 's': ['S12_grandma', 'S12_dad', 'S12_mum'], 'size': 0.5, 'lens': 28, 'yaw': 0},  # "Families sat down,"
    {'f': (801, 836), 's': ['S12_grandma'], 'size': 1.0, 'lens': 32, 'yaw': 10},                        # "read every page,"
    {'f': (837, 904), 's': ['S12_dad'], 'size': 1.0, 'lens': 32, 'yaw': -8},                             # "and picked out books"
 ]},
 'S15': {'segs': [
    {'f': (948, 986), 's': ['S15_girl', 'S15_kid'], 'size': 0.8, 'lens': 30, 'yaw': 0},                  # "tore off the wrap and found books"
    {'f': (987, 1015), 's': ['S15_girl'], 'size': 1.0, 'lens': 32, 'yaw': 6},                            # "It worked!"
 ]},
 'S16': {'segs': [
    {'f': (1009, 1040), 's': ['S16_custA'], 'size': 0.9, 'lens': 30, 'yaw': 8},                          # "Year after year,"
    {'f': (1041, 1073), 's': ['S16_custA', 'S16_custB'], 'size': 0.62, 'lens': 30, 'yaw': -6},           # "books stayed the number one gift."
 ]},
 'S17': {'expo': 0.3, 'segs': [
    {'f': (1067, 1118), 's': ['S17_c1'], 'size': 0.62, 'lens': 28, 'yaw': 0},                             # the #1 podium
    {'f': (1119, 1150), 's': ['S17_fisherman'], 'size': 0.9, 'lens': 32, 'yaw': 6},                        # "Even the fisherman's"
    {'f': (1151, 1177), 's': ['S17_boy', 'S17_girl'], 'size': 0.9, 'lens': 32, 'yaw': -6},                  # "kids got one."
 ]},
 'S19': {'expo': 0.3, 'segs': [
    {'f': (1171, 1267), 's': ['S19_bookseller'], 'size': 1.1, 'lens': 34, 'yaw': 8, 'push': 0.15},       # "But here's the thing, it was not just a love of stories."
 ]},
 'S20': {'expo': 0.6, 'segs': [
    {'f': (1261, 1305), 's': ['S20_sailor'], 'size': 0.85, 'lens': 30, 'yaw': 6},                         # "Back then, almost everything from abroad"
    {'f': (1306, 1346), 's': ['S20_customs'], 'size': 1.0, 'lens': 32, 'yaw': -8},                        # "was held back,"
 ]},
 'S21': {'segs': [
    {'f': (1340, 1454), 's': ['S21_customs'], 'size': 0.85, 'lens': 32, 'yaw': 8, 'push': 0.12},         # "but the rules for paper were looser ... Paper could still get in,"
 ]},
 'S23': {'expo': 0.7, 'segs': [
    {'f': (1448, 1480), 's': ['S23_printer'], 'size': 0.85, 'lens': 30, 'yaw': 6},                         # "so books took over"
    {'f': (1481, 1513), 's': ['S23_printer'], 'size': 1.15, 'lens': 32, 'yaw': -22},                       # "Christmas."
 ]},
 'S24': {'segs': [
    {'f': (1507, 1561), 's': ['S24_kid'], 'size': 1.0, 'lens': 32, 'yaw': 6},                              # "Today,"
 ]},
 'S25': {'expo': 0.4, 'segs': [
    {'f': (1555, 1606), 's': ['S25_teen'], 'size': 0.75, 'lens': 28, 'yaw': 0},                            # "the day that list lands is the day the holidays start,"
 ]},
 'S26': {'expo': 0.5, 'segs': [
    {'f': (1600, 1626), 's': ['S26_kid', 'S26_grandma', 'S26_postman'], 'size': 0.45, 'lens': 22, 'yaw': 20, 'pitch': 0.15},   # "and they call it the"
    {'f': (1627, 1650), 's': ['S26_kid'], 'size': 0.7, 'lens': 24, 'yaw': -25},                                                 # "Christmas Book"
    {'f': (1651, 1672), 's': ['S26_postman'], 'size': 0.8, 'lens': 26, 'yaw': 15},                                              # "Flood."
 ]},
}
