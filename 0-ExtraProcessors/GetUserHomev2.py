#!/usr/local/autopkg/python
#
# Copyright 2022 Graham Pugh
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import os
import subprocess

from autopkglib import Processor  # pylint: disable=import-error

__all__ = ["GetUserHomev2"]


class GetUserHomev2(Processor):
    """
    This processor returns the current user's Home Directory.
    """

    input_variables = {}
    output_variables = {}

    description = __doc__

    def main(self):
        """Main process."""
        try:
            current_user = subprocess.run(['scutil'], input='show State:/Users/ConsoleUser', capture_output=True, text=True)
            current_user = current_user.stdout.splitlines()
            current_user = [string for string in current_user if string.startswith("  Name")]
            current_user = current_user[0].replace("  Name : ","")
            user_home = f'/Users/{current_user}'
            self.env["user_home"] = user_home
            self.env["current_user"] = current_user
            self.output(f"Current user: {current_user}")
            self.output(f"User Home Directory: {user_home}")
        except Exception as e:
            self.output(f"User Home Directory could not be determined (error: {e})")


if __name__ == "__main__":
    PROCESSOR = GetUserHomev2()
    PROCESSOR.execute_shell()
