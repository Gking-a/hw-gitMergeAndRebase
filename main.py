# -*- coding: utf-8 -*-
#!/usr/bin/env python3
# Copyright 2021 zhangt2333. Modified to use git clone (bare) + git rev-list.
# Author-Github: github.com/zhangt2333
# Modified by: ChatGPT

import sys
import requests
import re
import os
import tempfile
import shutil
import subprocess
from typing import List, Optional

# 环境变量（保留原脚本用法）
username = os.environ["USERNAME"]
hw_index = int(re.findall(r'homework([0-9]+)', os.environ["ISSUE_TITLE"])[0])

def test(condition, message):
    print(("[ok] " if condition else "[wrong] ") + message)
    if not condition:
        sys.exit(-1)

def get_raw(url: str) -> str:
    # 保留原来的行为：拉取 raw.githubusercontent 文件内容（不去掉空格）
    resp = requests.get(url, timeout=30)
    resp.raise_for_status()
    return resp.text.replace(' ', '').replace('\t', '').replace('\n', '').replace('\r', '')

def get_commits_via_git(owner: str, repo: str, branch: str = "main", timeout: int = 300) -> List[str]:
    """
    Clone the remote repo as a bare repo into a temporary directory,
    run `git rev-list refs/heads/<branch>` to list commit SHAs (newest->oldest),
    then cleanup and return list of shas.
    """
    remote = f"https://github.com/{owner}/{repo}.git"
    tmpdir = tempfile.mkdtemp(prefix="tmp-repo-")
    try:
        # clone bare to tmpdir
        # note: clone may be large for big repos. For public repos it's usually OK.
        subprocess.run(["git", "clone", "--bare", remote, tmpdir],
                       check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=timeout)

        # Compose rev-list command for the branch ref
        rev_ref = f"refs/heads/{branch}"
        proc = subprocess.run(["git", "--git-dir", tmpdir, "rev-list", rev_ref],
                              check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=timeout)
        shas = [line.strip() for line in proc.stdout.splitlines() if line.strip()]
        return shas
    except subprocess.CalledProcessError as e:
        # git command failed (e.g., branch not found). Show stderr for debugging.
        err = e.stderr or str(e)
        raise RuntimeError(f"git command failed: {err}")
    finally:
        # remove temporary directory
        try:
            shutil.rmtree(tmpdir)
        except Exception:
            pass

# 以下保留你原先 hw1..hw4 的检查逻辑，只是把 BeautifulSoup 换成 git 查询
def hw1():
    shas = get_commits_via_git(username, 'hw-gitMergeAndRebase', 'master-1')
    # 保持和原脚本相同的命名：sha 变量为列表
    sha = shas
    test(len(sha) == 9, "commit_number=9")
    test(sha[1:] == [
        "07ad66a71ff56e2205ab495f1f871838ee5d09d2",
        "b0db239a6e6b8e2031fcd009237081bf3d6e1b31",
        "0a44654d64e16bfc24f96405dd8751307d87c59c",
        "1d21f4ccff3693b7646a913b69066ccbae611a17",
        "6ac0dad640dff27625f075c7bf3f7efb8240dec8",
        "4ed609c7e3969315580c47d78b3edb9b62d3386c",
        "3f211abfd8889f3d29d7e5ffad6315692f837386",
        "9b8530d8da65928ddabed2bb429f7c043b142267"
    ], "commit sha-1 check")
    A = get_raw(f'https://raw.githubusercontent.com/{username}/hw-gitMergeAndRebase/master-1/A.c')
    test('printf("A:agoodfeature");//A' in A, 'checking file A (want: \'printf("A: a good feature"); // A\')')
    B = get_raw(f'https://raw.githubusercontent.com/{username}/hw-gitMergeAndRebase/master-1/B.c')
    test('printf("B:agoodfeature");//B' in B, 'checking file B (want: \'printf("B: a good feature"); // B\')')
    C = get_raw(f'https://raw.githubusercontent.com/{username}/hw-gitMergeAndRebase/master-1/C.c')
    test('printf("C:agoodfeature");//C' in C, 'checking file C (want: \'printf("C: a good feature"); // C\')')

def hw2():
    shas = get_commits_via_git(username, 'hw-gitMergeAndRebase', 'my-feature-2')
    sha = shas
    test(len(sha) == 8, "commit_number=8")
    test(sha[3:] == [
        "1d21f4ccff3693b7646a913b69066ccbae611a17",
        "6ac0dad640dff27625f075c7bf3f7efb8240dec8",
        "4ed609c7e3969315580c47d78b3edb9b62d3386c",
        "3f211abfd8889f3d29d7e5ffad6315692f837386",
        "9b8530d8da65928ddabed2bb429f7c043b142267"
    ], "commit sha-1 check")
    A = get_raw(f'https://raw.githubusercontent.com/{username}/hw-gitMergeAndRebase/my-feature-2/A.c')
    test('printf("A:agoodfeature");//A' in A, 'checking file A (want: \'printf("A: a good feature"); // A\')')
    B = get_raw(f'https://raw.githubusercontent.com/{username}/hw-gitMergeAndRebase/my-feature-2/B.c')
    test('printf("B:agoodfeature");//B' in B, 'checking file B (want: \'printf("B: a good feature"); // B\')')
    C = get_raw(f'https://raw.githubusercontent.com/{username}/hw-gitMergeAndRebase/my-feature-2/C.c')
    test('printf("C:agoodfeature");//C' in C, 'checking file C (want: \'printf("C: a good feature"); // C\')')

def hw3():
    shas = get_commits_via_git(username, 'hw-gitMergeAndRebase', 'master-3')
    sha = shas
    test(len(sha) == 6, "commit_number=6")
    test(sha[1:] == [
        "1d21f4ccff3693b7646a913b69066ccbae611a17",
        "6ac0dad640dff27625f075c7bf3f7efb8240dec8",
        "4ed609c7e3969315580c47d78b3edb9b62d3386c",
        "3f211abfd8889f3d29d7e5ffad6315692f837386",
        "9b8530d8da65928ddabed2bb429f7c043b142267"
    ], "commit sha-1 check")
    A = get_raw(f'https://raw.githubusercontent.com/{username}/hw-gitMergeAndRebase/master-3/A.c')
    test('printf("A:agoodfeature");//A' in A, 'checking file A (want: \'printf("A: a good feature"); // A\')')
    B = get_raw(f'https://raw.githubusercontent.com/{username}/hw-gitMergeAndRebase/master-3/B.c')
    test('printf("B:agoodfeature");//B' in B, 'checking file B (want: \'printf("B: a good feature"); // B\')')
    C = get_raw(f'https://raw.githubusercontent.com/{username}/hw-gitMergeAndRebase/master-3/C.c')
    test('printf("C:agoodfeature");//C' in C, 'checking file C (want: \'printf("C: a good feature"); // C\')')

def hw4():
    shas = get_commits_via_git(username, 'hw-gitMergeAndRebase', 'my-feature')
    sha = shas
    test(len(sha) == 4, "commit_number=4")
    test(sha[1:] == [
        "4ed609c7e3969315580c47d78b3edb9b62d3386c",
        "3f211abfd8889f3d29d7e5ffad6315692f837386",
        "9b8530d8da65928ddabed2bb429f7c043b142267"
    ], "commit sha-1 check")
    A = get_raw(f'https://raw.githubusercontent.com/{username}/hw-gitMergeAndRebase/my-feature/A.c')
    test('printf("A:agoodfeature");//A' in A, 'checking file A (want: \'printf("A: a good feature"); // A\')')
    B = get_raw(f'https://raw.githubusercontent.com/{username}/hw-gitMergeAndRebase/my-feature/B.c')
    test('printf("B:agoodfeature");//B' in B, 'checking file B (want: \'printf("B: a good feature"); // B\')')
    C = get_raw(f'https://raw.githubusercontent.com/{username}/hw-gitMergeAndRebase/my-feature/C.c')
    test('printf("C:agoodfeature");//C' in C, 'checking file C (want: \'printf("C: a good feature"); // C\')')

methods = [hw1, hw2, hw3, hw4]
if __name__ == '__main__':
    try:
        methods[hw_index - 1]()
    except Exception as e:
        print("[error] Exception:", e)
        sys.exit(-1)

