"""
make.fun bounty entry: DIY fragrance formula inspired by Santal 33.
Writes the perfumer's recipe-card entry text to /output/entry.txt.
"""
import os

ENTRY_TEXT = """Santal 33 Formula (Kitchen Perfumery)
100 g batch | 20% concentrate in alcohol

CONCENTRATE - 20 g
Top   Cardamom oil .. 1.0 g
Heart Iris absolute . 2.5 g
      Violet leaf ... 1.5 g
Base  Sandalwood .... 7.5 g
      Cedarwood ..... 3.0 g
      Ambroxan ...... 2.0 g
      Leather accord  1.0 g
      Papyrus/cypriol 1.5 g
20 g concentrate + 80 g alcohol (SDA-40) = 100 g

Sandalwood-led, creamy, softly smoky. Ambroxan lifts the wood; leather and cypriol smoke under iris/violet powder. No note swamps the rest.

MIX ORDER
1. Base notes in a beaker; stir 2 min, rest 10 min.
2. Add heart; stir 2 min.
3. Add cardamom last (tops fade fastest).
4. Pour concentrate into alcohol; swirl, don't shake.

MACERATION
Capped, upright, cool, dark, 48h. Agitate daily; macerate 2-4 wks. Filter before wearing.

PATCH TEST
Dilute a drop of blend in carrier oil; apply to inner elbow. Wait 24h - stop if irritation. Flammable; avoid flame, heat, eyes. Keep from children.
""".strip()

MAX_CHARS = 1000


def write_entry(output_dir="/output", filename="entry.txt"):
    assert len(ENTRY_TEXT) <= MAX_CHARS, (
        f"ENTRY_TEXT is {len(ENTRY_TEXT)} chars, exceeds {MAX_CHARS} limit"
    )
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, filename)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    os.chmod(out_path, 0o644)
    return out_path


if __name__ == "__main__":
    path = write_entry()
    print(f"Wrote {len(ENTRY_TEXT)} characters to {path}")
