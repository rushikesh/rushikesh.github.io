---
title: "AWS Emulator: test against AWS without an AWS account"
date: 2026-11-14 09:00:00 -0800
categories: ["tech"]
tags: ["AWS", "AWS Emulator", "LocalStack", "developer tools", "testing", "ci/cd", "open source", "Docker"]
description: "AWS now has a free, official local emulator. How to set it up, what it won't catch, and how it compares with LocalStack."
render_with_liquid: false
---
Testing code that talks to AWS has always been awkward. You either pay for a real test account and clean up after yourself, mock everything and hope the mocks are right, or use a third-party emulator. This week AWS added an official option. AWS Emulator is a free program that runs on your machine and answers AWS API calls, with no AWS account needed.

## Table of Contents
{:.no_toc}

* TOC
{:toc}

## What is it?

[AWS Emulator](https://docs.aws.amazon.com/emulator/latest/userguide/what-is-service.html) serves an AWS-style endpoint on your laptop or CI server. You point the AWS CLI or an SDK at it and run your code as usual. Requests go to the emulator, so nothing is created in the cloud and nothing shows up on a bill.

The [source is on GitHub](https://github.com/aws/aws-emulator). It's written in Rust and released under CC0, which is close to public domain. It has no graphical interface.

## Try it

AWS publishes packages for Linux. On Debian or Ubuntu:

```bash
curl -fsSLo aws-emulator.deb https://downloads.aws.com/aws-emulator/packages/aws-emulator/LTS/latest/aws-emulator_amd64.deb
sudo apt-get install -y ./aws-emulator.deb
aws-emulator
```

On macOS and Windows you run it in Docker. There's no prebuilt image, so you build one from the [Dockerfile in the docs](https://docs.aws.amazon.com/emulator/latest/userguide/getting-started-docker.html).

The emulator listens on `https://127.0.0.1:9297` and writes its own credentials and certificate to your home folder. In a second terminal, point the CLI at it:

```bash
export AWS_ENDPOINT_URL=https://127.0.0.1:9297
export AWS_SHARED_CREDENTIALS_FILE=~/.aws/emulator/9297/emulator_credentials
export AWS_CONFIG_FILE=~/.aws/emulator/9297/config
export AWS_CA_BUNDLE=~/.aws/emulator/9297/ca.pem
export AWS_REGION=us-east-1
unset AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY AWS_SESSION_TOKEN AWS_PROFILE
```

Before you create anything, check where your commands are going:

```bash
aws sts get-caller-identity
```

If the account is `000000000000`, you're on the emulator. Now it's safe to experiment:

```bash
aws s3api create-bucket --bucket my-demo-bucket
aws s3api list-buckets --query 'Buckets[].Name'
```

Some SDKs and operations need [a few more settings](https://docs.aws.amazon.com/emulator/latest/userguide/point-sdk-to-emulator.html).

## What it won't catch

- **Permission mistakes.** It doesn't evaluate IAM policies the way AWS does. AWS says not to use it to test security.
- **Every difference from AWS.** Accuracy varies by service. AWS publishes [scores with each release](https://github.com/aws/aws-emulator/releases), so check the services you use. Operations it doesn't support yet return a `NotImplemented` error.
- **Multi-region behavior.** Resources aren't separated by region or account. Run one emulator per region if you need that.
- **Anything after a restart.** Everything lives in memory and disappears when the emulator stops. That's handy for clean tests and bad for a long-lived dev setup.

It also sends usage data to AWS by default. AWS says this never includes your code, credentials or request contents. To turn it off, start it with `aws-emulator --telemetry off`.

## AWS Emulator or LocalStack?

| | AWS Emulator | LocalStack |
|---|---|---|
| Cost | Free | [Free for non-commercial use](https://www.localstack.cloud/pricing), then from $39 per license a month, billed annually |
| Made by | AWS | Independent company |
| Saves state between runs | No | Yes, on supported plans |
| Extras | Minimal | Web app, Terraform and CDK integrations, IAM tooling, other clouds |

LocalStack [argues that the two aren't direct replacements](https://blog.localstack.cloud/aws-emulator-is-here-what-you-need-to-know/). It has an obvious interest in saying so, but the feature gap is real.

## The bottom line

For unit and integration tests that call a handful of AWS services, start with AWS Emulator. It's free, and a CI job no longer needs AWS credentials. Stay with LocalStack if you depend on saved state or its integrations. Either way, keep a small set of permission tests on real AWS.

<div id="quoteOfthePost" style="border: 2px solid grey; width: 100%; font-style: italic; display: block;">“All models are wrong, but some are useful.” -George Box</div>
