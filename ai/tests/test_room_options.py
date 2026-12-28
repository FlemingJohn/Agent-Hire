import pytest

from agenthire.voice.room_options_for import room_options_for
from agenthire.voice.voice_assignment import VoiceAssignment


@pytest.mark.parametrize("listens", [True, False])
def test_agents_stay_when_the_client_drops_and_only_the_lead_listens(listens):
    options = room_options_for(VoiceAssignment(agent_id="atlas", name="Atlas", voice="Deepak", listens_to_client=listens, invite_code="invite"))
    assert not options.close_on_disconnect
    assert (options.get_audio_input_options() is not None) == listens
