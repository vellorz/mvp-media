"""Head seat (owner Dec 19 23:05: no floating heads). One rule for every view and turn step:
the head disc's bottom sits HS_TARGET head widths BELOW the torso card's top opaque row (chin tucked into the bean top),
the value the pilot approved and production headseat.py (gap-audit/kit/face2/headseat.py) fixes to. A gap above
HS_MAX (+0.02 HW) is a float and FAILs (checks/headgap.py, headseat.py)."""
HS_TARGET = -0.078     # head widths (HW = head disc width incl. ink)
HS_MAX = 0.02
DISC_W_PX = 804        # face2 head disc width incl. ink (2 x RX_OUT)
DISC_RY_PX = 387
TORSO_TOP_ROW = 125    # every bodycards16c / kit _btop card: first opaque row (800 x 1050 frame)


def head_card_centre_z(torso_card_bottom_z, body_px_m, head_px_m, head_cy_px, head_card_h=1024, body_card_h=1050):
    """world z of the head card's centre so its disc bottom sits HS_TARGET HW into the torso top."""
    torso_top_z = torso_card_bottom_z + (body_card_h - TORSO_TOP_ROW) * body_px_m
    hw = DISC_W_PX * head_px_m
    disc_bottom_below_centre = (head_cy_px + DISC_RY_PX - head_card_h / 2) * head_px_m
    return torso_top_z + HS_TARGET * hw + disc_bottom_below_centre


def head_paste_row(torso_top_row_px, body_px, head_px, head_cy_px):
    """2D sheets: top row (in body pixels) at which to paste a head card scaled head_px/body_px."""
    hw = DISC_W_PX * head_px / body_px
    disc_bottom = torso_top_row_px - HS_TARGET * hw   # image rows grow downward: HS_TARGET < 0 puts the chin below the torso top
    return disc_bottom - (head_cy_px + DISC_RY_PX) * head_px / body_px
