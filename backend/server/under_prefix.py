from fastapi import FastAPI


def under_prefix(application: FastAPI, prefix: str) -> FastAPI:
    public = FastAPI(title=application.title, lifespan=lambda _: application.router.lifespan_context(application))
    public.mount(prefix, application)
    return public
