from livekit import api


def make_join_token(room_name: str, identity: str, display_name: str) -> str:
    return (
        api.AccessToken()
        .with_identity(identity)
        .with_name(display_name)
        .with_grants(api.VideoGrants(room_join=True, room=room_name, can_publish=True, can_subscribe=True, can_publish_data=False))
        .to_jwt()
    )
