# Biryani remake (2 Jan, user: "ಬಿರಿಯಾನಿ ವೀಡಿಯೋ ಸರಿ illa no detailing and natural video clips"):
# more detailed recipe steps in 5 cooking parts, documentary-natural footage. Writes spec_bi2_p1..p5.json.
import json, copy
base = json.load(open('spec_bi_p1.json'))
HANDS = ("Only the real weathered hands of an elderly Indian village woman with green glass and gold bangles and a maroon saree edge are seen; no faces, no child. "
         "The grandmother narrates off-screen in her low, soft elderly female voice; never a man's voice.")
LOOK = ("Real documentary footage, as if filmed by hand on a good camera in a real Karnataka village kitchen: true colours, natural imperfect daylight and firelight, "
        "real textures (soot-darkened clay pots, rough grinding stone, raw and cooked chicken with real meat texture, real rice grains, real steam and wood smoke), "
        "slight natural handheld movement, shallow depth of field; never CGI, never glossy, never cartoon, never 3D animation; vertical 9:16, bottom fifth kept simple for titles.")
def shot(i, a, b, frame, act, line, light="Soft natural morning daylight from a side window, real steam, true colours."):
    return {"id": i, "start_ms": a, "end_ms": b, "intention": "Detailed recipe step.",
            "framing": "Vertical real documentary close-up: " + frame, "action": act + " " + HANDS,
            "camera_movement": "Slow handheld push-in.", "lighting": light, "reference_ids": [], "dialogue": line, "transition": "cut"}
FIRE = "Warm flickering firelight from the firewood stove mixed with soft window daylight, real smoke and steam."
def spec(name, sb, extra, nofire=False):
    d = copy.deepcopy(base)
    d["blueprint"]["selection_reason"] = "Natural documentary-style village cooking reel with off-screen Kannada narration; no named template fits."
    d["brief"]["objective"] = "Sunday special donne biryani, detailed step by step, cooked village style on a firewood stove in a clay pot: " + extra
    d["brief"]["subject"] = "Real-looking close-ups of a village grandmother's hands cooking chicken donne biryani in a Karnataka village kitchen near Malavalli, Mandya."
    d["visual_direction"]["look"] = LOOK
    d["visual_direction"]["setting"] = ("A real old village kitchen near Malavalli, Mandya: mud firewood stove, soot-darkened clay pots, black grinding stone, steel and brass vessels, "
        "wooden plank, side window with morning light; no idols, pictures or writing.")
    d["visual_direction"]["continuity"] = "Same kitchen, same clay pot, same hands with green glass and gold bangles and maroon saree edge in every shot. No people's faces."
    d["visual_direction"]["concept"] = "A calm, detailed, real-looking village recipe: every step of donne biryani shown clearly, with quantities."
    d["output"]["duration_seconds"] = sb[-1]["end_ms"] // 1000
    d["storyboard"] = sb
    d["reference_images"] = [{"id": "duo", "role": "presenter", "subject_kind": "fictional",
        "description": "The narrator grandmother Gowri Ajji; she is heard only as the off-screen voice and is never shown in this clip, only her hands.",
        "preserve_details": ["Maroon saree edge, green glass and gold bangles on her hands", "Elderly warm female voice"],
        "source": {"kind": "canva_asset", "asset_id": "MAHcOmtCGwg"}}]
    d["audio"]["voice_direction"] = ("Only one voice in this clip: Ajji, a natural, affectionate 70-year-old village grandmother, warm mature female voice, low and soft, "
        "never squeaky, never a man. She narrates every line off-screen, slowly and clearly, in unhurried Mandya Kannada.")
    d["audio"]["ambience"] = "Real kitchen sounds: crackling firewood, sizzling ghee, stone grinding, water pouring, ladle on clay, morning birds outside; no whoosh."
    d["constraints"] = ["No faces and no child in this clip; only the elderly woman's hands.",
        "No lemon, no ginger, no green gram anywhere, not even in background bowls.", "Nobody eats on camera.",
        "Only the grandmother speaks, off-screen; never an adult male voice.",
        "Speech must be the exact Kannada lines, clear and conversational; each line spoken entirely within its own shot.",
        "No captions, subtitles, titles, signs, logos or lettering anywhere.",
        "Everything looks like real filmed footage: no CGI shine, no cartoon, no 3D animation look."]
    d["assumptions"] = ["Home-style donne biryani for about four people: half a kilo of chicken and two cups of rice; made without ginger or lemon."]
    if nofire:
        d["visual_direction"]["setting"] = ("A real old village kitchen near Malavalli, Mandya: the grinding stone sits on the clean mud floor by the window, far from the stove; "
            "brass and steel vessels, wooden plank; no stove, no fire and no flames visible in this clip; no idols, pictures or writing.")
        d["audio"]["ambience"] = "Real kitchen sounds: stone grinding, water pouring, bangles clinking, morning birds outside; no whoosh."
        d["visual_direction"]["look"] = LOOK.replace(" and firelight", "").replace(" and wood smoke", "")
        d["constraints"].append("No stove, fire, flames or burning wood anywhere in this clip; the grinding stone sits flat on the floor, never over a fire.")
    for x in sb: assert len(x["framing"]) <= 350, (name, x["id"], len(x["framing"]))
    assert len(json.dumps(d, ensure_ascii=False)) < 64000
    json.dump(d, open(f"spec_bi2_{name}.json", "w"), ensure_ascii=False, indent=1)

spec("p1", [
  shot("a", 0, 5000, "a big bunch of fresh mint and a bunch of fresh coriander being washed in a brass basin of water, leaves glistening", "The hands swish the greens in the water and lift them out dripping.", "ಒಂದು ಕಟ್ಟು ಪುದೀನ, ಒಂದು ಕಟ್ಟು ಕೊತ್ತಂಬರಿ ತೊಳೆದು ಇಟ್ಕೊ."),
  shot("b", 5000, 10000, "on a flat black grinding stone on the mud floor: the washed mint and coriander, eight green chillies, ten peeled garlic cloves, a piece of cinnamon, a few cloves and cardamom", "The hands place the chillies, garlic and whole spices on the greens.", "ಎಂಟು ಹಸಿಮೆಣಸು, ಹತ್ತು ಬೆಳ್ಳುಳ್ಳಿ, ಚಕ್ಕೆ, ಲವಂಗ, ಏಲಕ್ಕಿ ಸೇರಿಸು."),
  shot("c", 10000, 15000, "the grinding stone roller crushing everything into a smooth bright green paste with a little water", "The hands roll the stone back and forth and scoop the smooth green paste into a steel bowl.", "ರುಬ್ಬೋ ಕಲ್ಲಲ್ಲಿ ನುಣ್ಣಗೆ ರುಬ್ಬಿ, ಹಸಿರು ಮಸಾಲೆ ರೆಡಿ."),
], "green masala", True)
spec("p2", [
  shot("a", 0, 5000, "half a kilo of medium raw chicken pieces with bone being washed in a steel bowl of water", "The hands rinse the chicken pieces and drain the water.", "ಅರ್ಧ ಕೆಜಿ ಕೋಳಿ ಚೆನ್ನಾಗಿ ತೊಳೆದು ಇಟ್ಕೊ."),
  shot("b", 5000, 10000, "the chicken in the steel bowl with half a cup of thick curd, a pinch of turmeric, salt and half of the green paste", "The hands mix it all until every piece is coated green, then cover the bowl with a plate.", "ಅರ್ಧ ಕಪ್ ಮೊಸರು, ಅರಿಶಿನ, ಉಪ್ಪು, ಅರ್ಧ ಮಸಾಲೆ ಹಚ್ಚಿ, ಅರ್ಧ ಗಂಟೆ ಇಡು."),
  shot("c", 10000, 15000, "two cups of small short-grain jeerige sanna rice being rinsed in a steel bowl, the water turning milky, then left to soak", "The hands rinse the rice twice and pour fresh water over it to soak.", "ಎರಡು ಲೋಟ ಜೀರಿಗೆ ಸಣ್ಣ ಅಕ್ಕಿ ತೊಳೆದು, ಇಪ್ಪತ್ತು ನಿಮಿಷ ನೆನೆಸು."),
], "marinade and rice", True)
spec("p3", [
  shot("a", 0, 5000, "a soot-darkened clay pot on a mud firewood stove; two spoons of ghee and a little oil melting, then bay leaf, cinnamon and cloves added and sizzling", "The hands spoon in the ghee and drop in the whole spices.", "ಮಣ್ಣಿನ ಪಾತ್ರೆಲಿ ಎರಡು ಚಮಚ ತುಪ್ಪ, ಎಣ್ಣೆ, ಪಲಾವ್ ಎಲೆ, ಚಕ್ಕೆ, ಲವಂಗ.", FIRE),
  shot("b", 5000, 10000, "thin onion slices in the clay pot frying in ghee until deep golden brown and crisp at the edges (clearly brown, not white)", "The hands stir the onions with a wooden ladle until golden brown.", "ಎರಡು ಈರುಳ್ಳಿ ತೆಳ್ಳಗೆ ಹೆಚ್ಚಿ, ಕೆಂಪಗೆ ಹುರಿಯಬೇಕು.", FIRE),
  shot("c", 10000, 15000, "the green-coated raw marinated chicken pieces on the bone (curd and green masala, irregular real cut pieces, never round balls, never fried) tipped from the steel bowl onto the brown onions in the clay pot, simmering in a thick green gravy", "The hands stir the chicken and masala together and let it simmer.", "ಉಳಿದ ಮಸಾಲೆ, ಕೋಳಿ ಹಾಕಿ, ಹತ್ತು ನಿಮಿಷ ಬೇಯಿಸು.", FIRE),
], "frying and cooking the chicken")
spec("p4", [
  shot("a", 0, 5000, "three cups of water poured from a brass jug into the green chicken curry in the clay pot, then a pinch of salt added", "The hands pour the water and sprinkle salt.", "ಒಂದು ಲೋಟ ಅಕ್ಕಿಗೆ ಒಂದೂವರೆ ಲೋಟ ನೀರು, ಉಪ್ಪು ನೋಡು.", FIRE),
  shot("b", 5000, 10000, "the water boiling in the clay pot; the drained soaked short-grain rice poured in and gently stirred", "The hands add the rice and stir it gently once with the ladle.", "ನೀರು ಕುದಿದಾಗ ಅಕ್ಕಿ ಹಾಕಿ, ನಿಧಾನವಾಗಿ ಕಲಸು.", FIRE),
  shot("c", 10000, 15000, "a clay lid placed on the pot; a few glowing embers from the firewood stove placed on top of the lid; the fire below pulled down low", "The hands close the lid, put embers on top and pull some wood out of the stove.", "ಮುಚ್ಚಳ ಮುಚ್ಚಿ, ಮೇಲೆ ಕೆಂಡ ಇಟ್ಟು, ಇಪ್ಪತ್ತು ನಿಮಿಷ ದಮ್.", FIRE),
], "water, rice and dum")
spec("p5", [
  shot("a", 0, 5000, "the clay lid lifted off the finished green donne biryani, thick real steam, fluffy separate short grains and tender chicken", "The hands lift the lid and gently fluff the rice from the side with a ladle.", "ಹತ್ತು ನಿಮಿಷ ಬಿಟ್ಟು ಮುಚ್ಚಳ ತೆಗಿ, ಘಮಘಮ ಬಿರಿಯಾನಿ ರೆಡಿ!"),
  shot("b", 5000, 10000, "two areca-leaf cups (donne) filled with green biryani and a chicken piece each, a small steel bowl of onion curd raita beside them on a wooden plank", "The hands set the second leaf cup beside the first and place the raita bowl.", "ಅಡಿಕೆ ಎಲೆ ದೊನ್ನೆಲಿ, ಈರುಳ್ಳಿ ಮೊಸರು ಬಜ್ಜಿ ಜೊತೆ ಬಡಿಸು."),
], "serving")
print("ok")
