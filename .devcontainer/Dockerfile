FROM alpine:3.25

RUN <<EOF
set -xe

apk update
apk add --no-cache bash
apk cache clean
EOF

SHELL ["/bin/bash", "-c"]

RUN <<EOF
set -xeuo pipefail

apk update
apk add --no-cache python3 py3-pip py3-uv bash bash-completion git shadow util-linux wget curl ca-certificates nano vim gcc g++
apk cache clean
EOF

RUN touch /etc/gitconfig
RUN mv /etc/profile.d/color_prompt.sh.disabled /etc/profile.d/color_prompt.sh

RUN <<EOF
set -xeuo pipefail

addgroup -g 1000 build
adduser -D -u 1000 -G build build

chsh -s /bin/bash build
EOF

WORKDIR /home/build
USER build

CMD ["bash"]
