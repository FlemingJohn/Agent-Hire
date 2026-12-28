from music_synth.song_plan import Section


def plan_sections() -> list[Section]:
    return [
        Section(name="intro", first_bar=0, last_bar=2, kick=False, clap=False, hats=True, bass=False, pad=True, lead=False, arpeggio=True, riser_into_next=True, energy=0.35),
        Section(name="build", first_bar=3, last_bar=7, kick=True, clap=False, hats=True, bass=True, pad=True, lead=False, arpeggio=True, riser_into_next=True, energy=0.7),
        Section(name="first drop", first_bar=8, last_bar=10, kick=True, clap=True, hats=True, bass=True, pad=True, lead=True, arpeggio=False, riser_into_next=False, energy=1.0),
        Section(name="groove", first_bar=11, last_bar=17, kick=True, clap=True, hats=True, bass=True, pad=True, lead=False, arpeggio=True, riser_into_next=False, energy=0.66),
        Section(name="fall", first_bar=18, last_bar=18, kick=True, clap=False, hats=True, bass=True, pad=True, lead=False, arpeggio=False, riser_into_next=False, energy=0.45),
        Section(name="break", first_bar=19, last_bar=22, kick=False, clap=False, hats=False, bass=False, pad=True, lead=False, arpeggio=True, riser_into_next=True, energy=0.3),
        Section(name="second build", first_bar=23, last_bar=28, kick=True, clap=False, hats=True, bass=True, pad=True, lead=False, arpeggio=True, riser_into_next=True, energy=0.6),
        Section(name="second drop", first_bar=29, last_bar=34, kick=True, clap=True, hats=True, bass=True, pad=True, lead=True, arpeggio=False, riser_into_next=False, energy=1.0),
        Section(name="last groove", first_bar=35, last_bar=40, kick=True, clap=True, hats=True, bass=True, pad=True, lead=False, arpeggio=True, riser_into_next=False, energy=0.68),
        Section(name="outro", first_bar=41, last_bar=46, kick=False, clap=False, hats=False, bass=False, pad=True, lead=False, arpeggio=False, riser_into_next=False, energy=0.3),
    ]
