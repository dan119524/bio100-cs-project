"""Generate all 7 narrations using ElevenLabs young male voice."""
import os
import requests

API_KEY = "sk_cf758e4a780561d3596507f1ac125e55f16e7479cb90adba"
BASE = "https://api.elevenlabs.io/v1"
HEADERS = {"xi-api-key": API_KEY, "Content-Type": "application/json"}
OUT_DIR = "/Users/danieltewlde/bio100_cs_project/narration"

# "Liam - Energetic, Social Media Creator" young american male
VOICE_ID = "TX3LPaxmHKxFdv7VOQHJ"

NARRATIONS = [
    "Let's compare mitosis and meiosis. "
    "Mitosis produces two identical diploid cells, each with a full set of chromosomes. "
    "This is how your body grows and repairs itself. "
    "Meiosis, on the other hand, produces four unique haploid cells, called gametes. "
    "These are sperm and egg cells, each with half the chromosomes.",

    "Now we enter Prophase one of Meiosis. "
    "Homologous chromosomes, one from mom and one from dad, pair up in a process called synapsis. "
    "Then something amazing happens: crossing over. "
    "The chromatids exchange segments of D N A at points called chiasmata. "
    "This creates recombinant chromosomes, shown here in purple. "
    "This is one of the main sources of genetic variation.",

    "In Metaphase one, the homologous pairs line up at the metaphase plate. "
    "But here's the key: the orientation is completely random. "
    "Mom's chromosome could go to either side. "
    "This is called independent assortment, and it means each gamete gets a unique combination. "
    "With 23 pairs in humans, that's over 8 million possible arrangements.",

    "During Anaphase one, spindle fibers pull the homologous chromosomes to opposite poles. "
    "This is the critical difference from mitosis: "
    "the sister chromatids stay joined together. "
    "Only the homologs separate. "
    "Each pole now has one chromosome from each pair.",

    "In Telophase one, nuclear membranes reform around each set of chromosomes. "
    "The cytoplasm divides through cytokinesis. "
    "We now have two haploid daughter cells. "
    "Each cell has half the original number of chromosomes, "
    "but each chromosome still consists of two sister chromatids.",

    "Meiosis two is similar to mitosis. "
    "Both haploid cells divide again. "
    "This time, the sister chromatids finally separate. "
    "They line up at the metaphase plate, then get pulled to opposite poles. "
    "Note that these chromatids may not be identical, because of crossing over in Prophase one.",

    "And here's the final result: four genetically unique haploid cells. "
    "Each gamete contains 23 chromosomes in humans. "
    "No two are alike. "
    "The combination of crossing over and independent assortment generates "
    "millions of possible unique outcomes for each gamete. "
    "This genetic diversity is the foundation of sexual reproduction.",
]

os.makedirs(OUT_DIR, exist_ok=True)

print("Generating 7 narrations with ElevenLabs voice...\n")
for i, text in enumerate(NARRATIONS):
    print(f"  Scene {i}: {NARRATIONS[i][:50]}...")
    resp = requests.post(
        f"{BASE}/text-to-speech/{VOICE_ID}",
        headers=HEADERS,
        json={
            "text": text,
            "model_id": "eleven_multilingual_v2",
            "voice_settings": {
                "stability": 0.5,
                "similarity_boost": 0.75,
                "style": 0.0,
                "use_speaker_boost": True
            }
        }
    )
    if resp.status_code == 200:
        out_path = f"{OUT_DIR}/scene{i}.mp3"
        with open(out_path, "wb") as f:
            f.write(resp.content)
        print(f"  -> Saved scene{i}.mp3")
    else:
        print(f"  ERROR: {resp.status_code} - {resp.text}")
        break

print("\nDone!")
