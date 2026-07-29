"""Headless UE 5.8 Live Link Hub mono-video ingest."""

import argparse
import os
import socket
import tempfile
import unreal
from capture.devices import MonoVideoIngestDevice
from capture.ingest import ingest_takes
from capture.unreal_endpoint_manager import UnrealEndpointManager


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive-path", required=True)
    parser.add_argument("--host-name", default=socket.gethostname())
    parser.add_argument("--video-discovery-expression", default="<Auto>")
    parser.add_argument("--working-directory")
    args = parser.parse_args()
    archive = os.path.abspath(args.archive_path)
    if not os.path.exists(archive):
        raise RuntimeError("Archive path does not exist: " + archive)
    with UnrealEndpointManager(connect_timeout=10) as manager:
        manager.wait_for_endpoint_by_host_name(args.host_name, discovery_timeout=120)
        settings = unreal.IngestCapability_Options()
        settings.working_directory = args.working_directory or os.path.join(
            tempfile.gettempdir(), "ApexHybridMocapIngest")
        settings.audio.format = "wav"
        settings.audio.file_name_prefix = "audio"
        settings.video.format = "jpeg"
        settings.video.file_name_prefix = "frame"
        settings.upload_host_name = args.host_name
        with MonoVideoIngestDevice(
                archive, args.video_discovery_expression) as device:
            failed = ingest_takes(device, settings)
            if failed:
                raise RuntimeError("{} take(s) failed ingest".format(len(failed)))
    unreal.log("__HARNESS_OK__")


if __name__ == "__main__":
    main()
