"""Aloisius redrawn as a ligne-claire cartoon: closed outlines of one line weight, flat colour areas, no hatching, no shading.

The source figure is a 270-pixel JPG; tracing it pixel by pixel reproduces its blur (stubble becomes blobs, eyes lose their shape).  Here the figure is
described the way a cartoonist would ink it: every object is a closed shape with a tincture and an outline, drawn back to front, and what is in front hides
what is behind.  Coordinates are card pixels (the 1703 x 2400 rendering of QSL.svg), read off the registered JPG; the proportions are those of the source.

  wings      solid shapes, no outline; the feathers are slots (gaps) in the shape, open at the trailing edge, running towards the wing root
  legs, arms, hands, face, ear      skin
  nightshirt, foam, eyes            argent (white: an outline around bare paper)
  cap                               gules;  its label band and the lettering are set by prepare_card.label_on_cap
  mug                               or;     its emblem is set by prepare_card.hb_on_mug
  hair fringe, moustache, mouth, pupils, buttons      sable areas (spot blacks)
  nose, cheeks, lip, chin, collar, sleeve and belly folds, fingers    sable lines

Chip constraints built into the drawing: line weight LINE = 8 px (0.75 um on the line-work layer, which needs 0.44 um), every gap between two lines at least
8 px, every sable dot at least 12 px across (1.0 um2; the layer needs 0.5625 um2), feather slots SLOT = 7 px.
"""
import numpy as np, cv2

LINE = 8
SLOT = 7
SS = 4                                    # oversampling of the drawing canvas
BOX = (330, 225, 1270, 1215)              # x0, y0, x1, y1 of the canvas in card pixels
TINCTURES = ["none", "argent", "skin", "orange", "red", "yellow", "blue"]
RGB = {"argent": (255, 255, 255), "skin": (232, 216, 190), "orange": (222, 122, 70), "red": (220, 0, 0), "yellow": (248, 214, 25), "blue": (125, 170, 215)}
INK = (5, 5, 5)


def curve(pts, n=14):
    """Smooth open curve through pts (uniform Catmull-Rom); two points give a straight line."""
    p = np.asarray(pts, float)
    if len(p) == 2:
        return p
    q = np.vstack([p[0], p, p[-1]])
    out = []
    for i in range(1, len(q) - 2):
        p0, p1, p2, p3 = q[i - 1], q[i], q[i + 1], q[i + 2]
        t = np.linspace(0, 1, n, endpoint=False)[:, None]
        out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t ** 2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(p[-1][None])
    return np.vstack(out)


def loop(pts, n=14):
    """Smooth closed curve through pts."""
    p = np.asarray(pts, float)
    q = np.vstack([p[-1], p, p[0], p[1]])
    out = []
    for i in range(1, len(q) - 2):
        p0, p1, p2, p3 = q[i - 1], q[i], q[i + 1], q[i + 2]
        t = np.linspace(0, 1, n, endpoint=False)[:, None]
        out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t ** 2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    return np.vstack(out)


def path(*segments):
    """Closed outline from segments; each segment is smooth through its points, two segments meet in a corner."""
    return np.vstack([curve(s)[:-1] for s in segments])


def ellipse(cx, cy, rx, ry, n=72):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([cx + rx * np.cos(t), cy + ry * np.sin(t)], 1)


class Canvas:
    def __init__(self):
        x0, y0, x1, y1 = BOX
        self.o = np.array([x0, y0], float)
        self.shape = ((y1 - y0) * SS, (x1 - x0) * SS)
        self.tinct = np.zeros(self.shape, np.uint8)
        self.ink = np.zeros(self.shape, np.uint8)
        self.plate = {}                   # tincture -> area that runs through under what is drawn on it (the face under eyes, hair, cap)

    def _px(self, pts):
        return np.round((np.asarray(pts, float) - self.o) * SS).astype(np.int32)

    def _mask(self, pts):
        m = np.zeros(self.shape, np.uint8); cv2.fillPoly(m, [self._px(pts)], 1); return m > 0

    def shape_(self, pts, tincture, outline=True, plate=False):
        """Closed shape: flat tincture, hides what was drawn before, outline of LINE px centred on its border.
        plate: what is drawn on this shape later lies on top of it; the shape's metal runs through underneath as one solid plate."""
        m = self._mask(pts)
        if plate:
            self.plate[tincture] = self.plate.get(tincture, np.zeros(self.shape, bool)) | m
        self.tinct[m] = TINCTURES.index(tincture); self.ink[m] = 0
        if outline:
            cv2.polylines(self.ink, [self._px(pts)], True, 1, LINE * SS, cv2.LINE_8)

    def black(self, pts):
        """Sable area (spot black); the tincture below stays, so that area runs through underneath."""
        self.ink[self._mask(pts)] = 1

    def line(self, pts, smooth=True, w=LINE):
        p = self._px(curve(pts) if smooth else pts)
        cv2.polylines(self.ink, [p], False, 1, int(w * SS), cv2.LINE_8)
        for q in (p[0], p[-1]):
            cv2.circle(self.ink, (int(q[0]), int(q[1])), int(w * SS / 2), 1, -1)

    def dot(self, c, r):
        q = self._px([c])[0]; cv2.circle(self.ink, (int(q[0]), int(q[1])), int(r * SS), 1, -1)

    def slot(self, pts, tincture):
        """A gap of SLOT px in an area of the given tincture (reverse line)."""
        m = np.zeros(self.shape, np.uint8); p = self._px(curve(pts))
        cv2.polylines(m, [p], False, 1, SLOT * SS, cv2.LINE_8)
        cv2.circle(m, (int(p[-1][0]), int(p[-1][1])), int(SLOT * SS / 2), 1, -1)
        self.tinct[(m > 0) & (self.tinct == TINCTURES.index(tincture))] = 0

    def result(self, card_shape):
        """-> dict of card-size arrays: rgb, alpha (drawn at all), ink (bool), tinct (index into TINCTURES)."""
        x0, y0, x1, y1 = BOX; h, w = y1 - y0, x1 - x0
        ink = cv2.resize(self.ink.astype(np.float32), (w, h), interpolation=cv2.INTER_AREA) >= 0.5
        tinct = self.tinct[SS // 2::SS, SS // 2::SS]
        H, W = card_shape
        out = {"ink": np.zeros((H, W), bool), "tinct": np.zeros((H, W), np.uint8)}
        out["ink"][y0:y1, x0:x1] = ink; out["tinct"][y0:y1, x0:x1] = tinct
        rgb = np.full((H, W, 3), 255, np.uint8)
        for i, n in enumerate(TINCTURES):
            if n in RGB:
                rgb[out["tinct"] == i] = RGB[n]
        rgb[out["ink"]] = INK
        out["rgb"] = rgb; out["alpha"] = (out["tinct"] > 0) | out["ink"]
        out["plate"] = {}
        for t, pm in self.plate.items():
            full = np.zeros((H, W), bool); full[y0:y1, x0:x1] = pm[SS // 2::SS, SS // 2::SS]
            out["plate"][t] = full
        return out


def draw(card_shape, brim):
    """Draw the figure.  brim(x) -> y of the arched lower edge of the cap's label band (= upper edge of the hair fringe), measured in the JPG."""
    c = Canvas()

    # ---- wings: behind everything.  Leading edge smooth, trailing edge four feather lobes; three feather slots from the notches towards the root
    c.shape_(path([(592, 600), (565, 590), (520, 556), (470, 527), (410, 505), (360, 492), (343, 492)],
                  [(343, 492), (345, 520), (368, 552), (397, 546)], [(397, 546), (395, 572), (414, 590), (440, 582)],
                  [(440, 582), (440, 612), (458, 632), (482, 622)], [(482, 622), (482, 650), (495, 668), (530, 680)], [(530, 680), (592, 600)]), "blue", outline=False)
    for s in ([(397, 546), (450, 558), (510, 585), (545, 603)], [(440, 582), (480, 596), (520, 612)], [(482, 622), (505, 628), (530, 640)]):
        c.slot(s, "blue")
    c.shape_(path([(1000, 560), (1030, 500), (1060, 452), (1120, 404), (1180, 376), (1240, 357)],
                  [(1240, 357), (1246, 385), (1228, 410), (1200, 415)], [(1200, 415), (1205, 445), (1188, 470), (1160, 472)],
                  [(1160, 472), (1166, 502), (1150, 528), (1124, 528)], [(1124, 528), (1127, 558), (1105, 585), (1065, 598), (1010, 590)], [(1010, 590), (1000, 560)]),
             "blue", outline=False)
    for s in ([(1200, 415), (1150, 440), (1090, 490), (1055, 530)], [(1160, 472), (1120, 497), (1085, 530), (1065, 555)], [(1124, 528), (1100, 548), (1075, 572)]):
        c.slot(s, "blue")

    # ---- legs and feet (the pack on the bear hides the ankles: it is drawn later, with the rest of the card)
    c.shape_(loop([(645, 1040), (650, 1075), (662, 1100), (666, 1122), (640, 1135), (600, 1146), (572, 1153), (560, 1166), (573, 1180), (620, 1177), (665, 1165),
                   (700, 1150), (712, 1120), (700, 1085), (690, 1040)]), "skin")
    c.shape_(loop([(935, 1040), (937, 1085), (930, 1120), (925, 1150), (960, 1162), (1020, 1173), (1065, 1177), (1079, 1163), (1070, 1147), (1030, 1139),
                   (990, 1128), (968, 1110), (962, 1085), (968, 1040)]), "skin")

    # ---- left arm (his right), the fist on the hip comes after the shirt
    c.shape_(loop([(470, 700), (447, 730), (440, 765), (450, 800), (465, 825), (485, 845), (497, 868), (505, 885), (512, 850), (527, 805), (545, 775), (520, 730)]), "skin")

    # ---- nightshirt
    c.shape_(path([(600, 612), (462, 705)], [(462, 705), (540, 777)],
                  [(540, 777), (522, 815), (508, 855), (501, 900), (500, 950), (503, 1000), (505, 1026)],
                  [(505, 1026), (570, 1036), (635, 1043), (710, 1049), (788, 1051), (865, 1048), (941, 1041), (1000, 1031), (1048, 1019)],
                  [(1048, 1019), (1055, 985), (1063, 948)], [(1063, 948), (1100, 970), (1137, 990)],
                  [(1137, 990), (1112, 940), (1094, 880), (1086, 820), (1084, 770), (1086, 728)],
                  [(1086, 728), (1078, 690), (1060, 650), (1035, 612), (1010, 585), (985, 560)], [(985, 560), (800, 560), (600, 612)]), "argent")
    c.line([(580, 688), (574, 730), (557, 760), (540, 777)])                                   # left armpit fold
    c.line([(953, 680), (968, 712), (986, 746)]); c.line([(987, 747), (1082, 728)], smooth=False)   # right sleeve: fold and hem
    c.line([(648, 626), (655, 655), (685, 668), (718, 662), (733, 641)])                       # collar, two lobes
    c.line([(757, 641), (768, 668), (800, 676), (832, 664), (845, 630)])
    for b in ((706, 692), (694, 726), (682, 760)):                                             # three buttons
        c.dot(b, 7)
    c.line([(604, 800), (636, 810), (668, 806)])                                               # belly fold

    # ---- fist on the hip
    c.shape_(loop([(497, 868), (478, 878), (455, 888), (446, 908), (455, 926), (450, 940), (470, 947), (495, 937), (510, 915), (510, 885)]), "skin")
    c.line([(448, 906), (474, 904)], smooth=False); c.line([(452, 924), (476, 922)], smooth=False)

    # ---- right forearm with the hand on the handle, mug, foam
    c.line([(972, 834), (976, 868), (964, 894), (946, 902)])                                   # handle below the hand
    c.shape_(path([(757, 772), (760, 880), (763, 975)], [(763, 975), (790, 992), (850, 998), (905, 990), (940, 966)], [(940, 966), (944, 880), (946, 772)],
                  [(946, 772), (757, 772)]), "yellow")
    c.shape_(path([(760, 790), (742, 792), (726, 777), (733, 760), (720, 746), (730, 731), (746, 724), (741, 709), (757, 695), (752, 684), (772, 674), (800, 679),
                   (816, 666), (846, 669), (862, 659), (891, 656), (916, 665), (926, 682), (923, 700), (941, 714), (936, 735), (950, 751), (945, 768)],
                  [(945, 768), (925, 778), (912, 766), (900, 772), (897, 800), (890, 816), (876, 820), (866, 800), (860, 766), (845, 762), (835, 778), (823, 762),
                   (805, 766), (792, 782), (780, 771), (770, 787), (760, 790)]), "argent")
    c.line([(852, 728), (866, 738), (882, 730)]); c.line([(770, 706), (786, 696), (803, 700)])  # two bubbles of foam
    c.shape_(loop([(987, 747), (1035, 737), (1082, 729), (1080, 772), (1070, 812), (1020, 823), (968, 838), (950, 815), (947, 785), (962, 768)]), "skin")
    c.line([(950, 803), (972, 801)], smooth=False); c.line([(952, 821), (974, 819)], smooth=False)

    # ---- head: ear, face
    c.shape_(loop([(1002, 428), (1020, 426), (1041, 435), (1053, 455), (1048, 477), (1031, 491), (1008, 494), (1000, 462)]), "skin")
    c.line([(1021, 448), (1032, 458), (1028, 472)])
    c.shape_(loop([(633, 363), (600, 380), (573, 403), (553, 433), (542, 470), (540, 507), (548, 540), (563, 567), (587, 593), (617, 613), (653, 628), (693, 637),
                   (740, 641), (787, 639), (833, 632), (880, 617), (920, 597), (953, 577), (980, 550), (995, 523), (1003, 490), (1006, 455), (1005, 425), (1002, 397),
                   (975, 372), (930, 352), (870, 338), (790, 330), (700, 335), (660, 347)]), "skin", plate=True)
    # cap: flat-topped porter's cap; its lower edge follows the brim curve where the label band sits
    bx = np.linspace(872, 636, 30)
    arc = [(float(x), float(brim(x))) for x in bx]
    c.shape_(path([(630, 243), (700, 238), (800, 236), (890, 241)], [(890, 241), (963, 253), (1047, 297)], [(1047, 297), (1030, 340), (1000, 397)],
                  [(1000, 397), (980, 389), (937, 373), (900, 360)] + arc, [arc[-1], (630, 243)]), "orange")
    # hair fringe below the brim: three locks
    c.black(np.array(arc[::-1] + [(860, 366), (820, 370), (785, 374), (766, 378), (757, 380), (750, 404), (743, 381), (735, 381), (726, 412), (717, 381), (709, 381),
                                  (700, 404), (691, 380), (665, 378), (645, 372), (634, 366)], float))      # valleys between the locks are flat (8 px)
    # eyes: rolled up towards heaven; the pupil sits on the outline
    c.shape_(ellipse(657, 400, 23, 23), "argent"); c.dot((654, 397), 6)      # pupils free of the outline (8 px clear), up and to the left
    c.shape_(ellipse(792, 402, 24, 24), "argent"); c.dot((788, 398), 6)
    c.line([(661, 417), (653, 432), (653, 450), (664, 466), (690, 477), (717, 480), (747, 476), (770, 464), (782, 447), (784, 430), (788, 424)])      # nose
    c.black(np.array([(657, 466), (677, 478), (717, 482), (753, 478), (781, 462), (797, 472), (812, 500), (804, 519), (789, 511), (727, 512), (721, 529), (714, 514),
                      (706, 514), (699, 528), (692, 513), (684, 513), (677, 526), (670, 511), (662, 511), (653, 522), (645, 512), (651, 490)], float))                                   # moustache
    c.black(loop([(727, 512), (731, 540), (741, 560), (757, 570), (772, 563), (782, 542), (787, 509), (757, 505)]))                                 # open mouth
    m = c._mask(ellipse(757, 551, 13, 10)); c.tinct[m] = TINCTURES.index("red"); c.ink[m] = 0                                                       # tongue
    c.line([(727, 578), (740, 589), (760, 592), (780, 584), (792, 570)])                                                                            # lower lip
    c.line([(774, 610), (800, 597)], smooth=False); c.line([(790, 623), (812, 612)], smooth=False)                                                  # chin
    c.line([(598, 425), (616, 440), (621, 460), (611, 478), (591, 487), (568, 478)])                                                                # cheeks
    c.line([(830, 463), (840, 487), (863, 503), (890, 500), (907, 481), (909, 460)])
    return c.result(card_shape)
