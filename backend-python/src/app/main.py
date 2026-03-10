from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from strawberry.fastapi import GraphQLRouter

from .api.graphql.schema import get_context, schema
from .api.rest import auth, clicks, jobs, messages
from .database.session import engine
from .models.base import Base
from .models.job import Job  # noqa: F401
from .models.user import User  # noqa: F401
from .models.user_job_click import UserJobClick  # noqa: F401
from .seed import seed as seed_app_data

# Drop and recreate database tables
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

# Seed the database
try:
    seed_app_data()
except Exception as e:
    print(f"Error seeding database: {e}")

app = FastAPI(title="Brex Interview Playground")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include REST API routers
app.include_router(auth.router, prefix="/api")
app.include_router(jobs.router, prefix="/api")
app.include_router(messages.router, prefix="/api")
app.include_router(clicks.router, prefix="/api")

# Add GraphQL endpoint
graphql_app = GraphQLRouter(schema, context_getter=get_context)
app.include_router(graphql_app, prefix="/graphql")
