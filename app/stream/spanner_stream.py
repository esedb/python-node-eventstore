from dataclasses import dataclass
from google.cloud import spanner
from google.cloud.spanner_v1 import param_types, Transaction
from google.cloud.spanner_admin_database_v1.types import spanner_database_admin
from app.typ import Messenger


@dataclass
class SpannerConfig:
    project_id: str
    instance_id: str
    database_id: str
    change_stream_name: str
    heartbeat_ms: int = 30000
    batch_sleep_secs: float = 1.0


class SpannerStream:
    def __init__(self, config: SpannerConfig, messenger: Messenger):
        self.client = spanner.Client(project=config.project_id)
        self.instance = self.client.instance(config.instance_id)
        self.database = self.instance.database(config.database_id)
        self.change_stream_name = config.change_stream_name
        self.heartbeat_ms = config.heartbeat_ms
        self.batch_sleep_secs = config.batch_sleep_secs

        # The read function name for GoogleSQL dialect
        self.read_fn = f"READ_{config.change_stream_name}"
        

    def _create_stream(self, transaction: Transaction):
        create_store_sql = (
            f"""CREATE TABLE IF NOT EXIST event_store (
                id UUID NOT NULL,
                aggregate_id JSON,
                event VARCHAR(200),
                data JSON,
                sequence_id INT64,
                PRIMARY KEY (id),
                version int
                );"""
        )
        with self.database.snapshot() as snapshot:
            snapshot.execute_sql(create_store_sql)
            
        



   