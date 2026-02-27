# from __future__ import annotations

# from dataclasses import dataclass
# from typing import Mapping, Sequence, Optional, Callable

# from airflow.providers.docker.operators.docker import DockerOperator

# from lib.spark_task import spark_task


# @dataclass(frozen=True)
# class SparkJobSpec:
#     task_id: str
#     app_name: str
#     job_file: str  # путь относительно /work/jobs внутри контейнера
#     extra_confs: Optional[Mapping[str, str]] = None
#     extra_args: Optional[Sequence[str]] = None
#     debug: bool = False


# def make_spark_task(spec: SparkJobSpec) -> DockerOperator:
#     return spark_task(
#         task_id=spec.task_id,
#         app_name=spec.app_name,
#         job_file=spec.job_file,
#         extra_confs=spec.extra_confs,
#         extra_args=spec.extra_args,
#         debug=spec.debug,
#     )


# def chain(tasks: Sequence[DockerOperator]) -> None:
#     for a, b in zip(tasks, tasks[1:]):
#         a >> b
        
