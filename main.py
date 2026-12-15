import os

ENTRY = (
    "LOCK verbatim;slots only:Mara Venn,34,long oval face,high cheekbones,narrow jaw,"
    "pointed chin;eyes wide-set(one eye-width apart),deep amber,heavy lids;straight dark "
    "brows low over eyes;long straight nose,narrow bridge,small nostrils;thin lips,fuller lower,"
    "level corners;olive skin,pores,nose freckles,mole left jaw;black center-part "
    "hair,sharp hairline,widow's peak. Style:35mm,muted teal-amber,fine grain,"
    "halation,no sharpening. Light:key camera-left 45deg,3200K warm;cyan rim behind-right;"
    "deep-shadow contrast,catchlights 10 o'clock.\n"
    "TEMPLATE:[LOCK]+[SCENE=tram stop]+[POSE=arms crossed]+[WARDROBE=trench]+"
    "[CAMERA=50mm eye-level close-up]\n"
    "3 SCENES,LOCK:1 tram stop/trench/arms crossed 2 dawn bakery/apron/tray,looking "
    "left 3 night train/burgundy sweater/chin on hand\n"
    "CHECK pass/fail:eye spacing+amber+mole+widow's peak exact?5 unfused fingers/hand?key "
    "left,rim cyan right,catchlights 10?teal/amber only,no magenta creep?fine grain,pores,"
    "no plastic skin?Fail=regenerate;never edit LOCK."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
