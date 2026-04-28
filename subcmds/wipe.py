# Copyright (C) 2025 The Android Open Source Project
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

import os
import sys
from typing import List

from command import Command
from error import GitError
from error import RepoExitError
import platform_utils
from project import DeleteWorktreeError


class Error(RepoExitError):
    """Exit error when wipe command fails."""


class Wipe(Command):
    """Delete projects from the worktree and .repo"""

    COMMON = True
    helpSummary = "Wipe projects from the worktree"
    helpUsage = """
%prog <project>...
"""
    helpDescription = """
The '%prog' command removes the specified projects from the worktree
(the checked out source code) and deletes the project's git data from `.repo`.

This is a destructive operation and cannot be undone.

Projects can be specified either by name, or by a relative or absolute path
to the project's local directory.

Examples:

  # Wipe the project "platform/build" by name:
  $ repo wipe platform/build

  # Wipe the project at the path "build/make":
  $ repo wipe build/make
"""

    def _Options(self, p):
        # TODO(crbug.com/gerrit/393383056): Add --broken option to scan and
        # wipe broken projects.
        pass

    def ValidateOptions(self, opt, args: List[str]):
        pass

    def Execute(self, opt, args: List[str]):
        # Get all projects to handle shared object directories.
        pass
