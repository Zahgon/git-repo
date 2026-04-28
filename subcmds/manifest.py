# Copyright (C) 2009 The Android Open Source Project
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import enum
import json
import optparse
import os
import sys

from command import PagedCommand
from repo_logging import RepoLogger


logger = RepoLogger(__file__)


class OutputFormat(enum.Enum):
    """Type for the requested output format."""

    # Canonicalized manifest in XML format.
    XML = enum.auto()

    # Canonicalized manifest in JSON format.
    JSON = enum.auto()


class Manifest(PagedCommand):
    COMMON = False
    helpSummary = "Manifest inspection utility"
    helpUsage = """
%prog [-o {-|NAME.xml}] [-m MANIFEST.xml] [-r]
"""
    _helpDescription = """

With the -o option, exports the current manifest for inspection.
The manifest and (if present) local_manifests/ are combined
together to produce a single manifest file.  This file can be stored
in a Git repository for use during future 'repo init' invocations.

The -r option can be used to generate a manifest file with project
revisions set to the current commit hash.  These are known as
"revision locked manifests", as they don't follow a particular branch.
In this case, the 'upstream' attribute is set to the ref we were on
when the manifest was generated.  The 'dest-branch' attribute is set
to indicate the remote ref to push changes to via 'repo upload'.

Multiple output formats are supported via --format.  The default output
is XML, and formats are generally "condensed".  Use --pretty for more
human-readable variations.
"""

    @property
    def helpDescription(self):
        pass

    def _Options(self, p):
        pass

    def _Output(self, opt):
        # If alternate manifest is specified, override the manifest file that
        # we're using.
        pass

    def ValidateOptions(self, opt, args):
        pass

    def Execute(self, opt, args):
        pass
