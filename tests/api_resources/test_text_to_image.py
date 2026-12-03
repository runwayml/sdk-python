# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from runwayml import RunwayML, AsyncRunwayML
from tests.utils import assert_matches_type
from runwayml.types import TextToImageCreateResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestTextToImage:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create_overload_1(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="gen4_image_turbo",
            prompt_text="x",
            ratio="1024:1024",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_1(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="gen4_image_turbo",
            prompt_text="x",
            ratio="1024:1024",
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "tag": "tag",
                }
            ],
            content_moderation={"public_figure_threshold": "auto"},
            seed=0,
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_1(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="gen4_image_turbo",
            prompt_text="x",
            ratio="1024:1024",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_1(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="gen4_image_turbo",
            prompt_text="x",
            ratio="1024:1024",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_2(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="gen4_image",
            prompt_text="x",
            ratio="1024:1024",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_2(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="gen4_image",
            prompt_text="x",
            ratio="1024:1024",
            content_moderation={"public_figure_threshold": "auto"},
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "tag": "tag",
                }
            ],
            seed=0,
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_2(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="gen4_image",
            prompt_text="x",
            ratio="1024:1024",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_2(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="gen4_image",
            prompt_text="x",
            ratio="1024:1024",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_3(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="gpt_image_2",
            prompt_text="x",
            ratio="2048:880",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_3(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="gpt_image_2",
            prompt_text="x",
            ratio="2048:880",
            background="transparent",
            output_count=1,
            quality="low",
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "tag": "tag",
                }
            ],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_3(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="gpt_image_2",
            prompt_text="x",
            ratio="2048:880",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_3(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="gpt_image_2",
            prompt_text="x",
            ratio="2048:880",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_4(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="gemini_image3.1_flash",
            prompt_text="x",
            ratio="512:512",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_4(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="gemini_image3.1_flash",
            prompt_text="x",
            ratio="512:512",
            output_count=1,
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "subject": "object",
                    "tag": "tag",
                }
            ],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_4(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="gemini_image3.1_flash",
            prompt_text="x",
            ratio="512:512",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_4(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="gemini_image3.1_flash",
            prompt_text="x",
            ratio="512:512",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_5(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="muse_image",
            prompt_text="x",
            ratio="2352:1008",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_5(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="muse_image",
            prompt_text="x",
            ratio="2352:1008",
            output_count=1,
            output_format="webp",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_5(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="muse_image",
            prompt_text="x",
            ratio="2352:1008",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_5(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="muse_image",
            prompt_text="x",
            ratio="2352:1008",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_6(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="seedream5_pro",
            prompt_text="x",
            ratio="1024:1024",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_6(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="seedream5_pro",
            prompt_text="x",
            ratio="1024:1024",
            grounding=True,
            output_count=1,
            output_format="png",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_6(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="seedream5_pro",
            prompt_text="x",
            ratio="1024:1024",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_6(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="seedream5_pro",
            prompt_text="x",
            ratio="1024:1024",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_7(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="seedream5_lite",
            prompt_text="x",
            ratio="2048:2048",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_7(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="seedream5_lite",
            prompt_text="x",
            ratio="2048:2048",
            grounding=True,
            output_count=1,
            output_format="png",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_7(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="seedream5_lite",
            prompt_text="x",
            ratio="2048:2048",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_7(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="seedream5_lite",
            prompt_text="x",
            ratio="2048:2048",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_8(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="grok_imagine_image_2",
            prompt_text="x",
            ratio="1024:1024",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_8(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="grok_imagine_image_2",
            prompt_text="x",
            ratio="1024:1024",
            edit=True,
            output_count=1,
            quality="low",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_8(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="grok_imagine_image_2",
            prompt_text="x",
            ratio="1024:1024",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_8(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="grok_imagine_image_2",
            prompt_text="x",
            ratio="1024:1024",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_9(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="gemini_image3.1_flash_lite",
            prompt_text="x",
            ratio="1024:1024",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_9(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="gemini_image3.1_flash_lite",
            prompt_text="x",
            ratio="1024:1024",
            output_count=1,
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "subject": "object",
                    "tag": "tag",
                }
            ],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_9(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="gemini_image3.1_flash_lite",
            prompt_text="x",
            ratio="1024:1024",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_9(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="gemini_image3.1_flash_lite",
            prompt_text="x",
            ratio="1024:1024",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_10(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="gemini_image3_pro",
            prompt_text="xxx",
            ratio="1344:768",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_10(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="gemini_image3_pro",
            prompt_text="xxx",
            ratio="1344:768",
            output_count=1,
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "subject": "object",
                    "tag": "tag",
                }
            ],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_10(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="gemini_image3_pro",
            prompt_text="xxx",
            ratio="1344:768",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_10(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="gemini_image3_pro",
            prompt_text="xxx",
            ratio="1344:768",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_11(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="gpt_image_2_5_flare",
            prompt_text="x",
            ratio="2048:880",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_11(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="gpt_image_2_5_flare",
            prompt_text="x",
            ratio="2048:880",
            background="opaque",
            output_count=1,
            quality="low",
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "tag": "tag",
                }
            ],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_11(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="gpt_image_2_5_flare",
            prompt_text="x",
            ratio="2048:880",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_11(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="gpt_image_2_5_flare",
            prompt_text="x",
            ratio="2048:880",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_12(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="gpt_image_2_5_sunburst",
            prompt_text="x",
            ratio="2048:880",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_12(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="gpt_image_2_5_sunburst",
            prompt_text="x",
            ratio="2048:880",
            background="transparent",
            output_count=1,
            quality="low",
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "tag": "tag",
                }
            ],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_12(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="gpt_image_2_5_sunburst",
            prompt_text="x",
            ratio="2048:880",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_12(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="gpt_image_2_5_sunburst",
            prompt_text="x",
            ratio="2048:880",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_13(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="bria_fibo_1_5",
            prompt_text="x",
            ratio="1024:1024",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_13(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="bria_fibo_1_5",
            prompt_text="x",
            ratio="1024:1024",
            output_format="png",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
            seed=0,
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_13(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="bria_fibo_1_5",
            prompt_text="x",
            ratio="1024:1024",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_13(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="bria_fibo_1_5",
            prompt_text="x",
            ratio="1024:1024",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_14(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="bria_fibo_edit_1_5",
            prompt_text="x",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_14(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="bria_fibo_edit_1_5",
            prompt_text="x",
            output_format="png",
            ratio="1024:1024",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
            seed=0,
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_14(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="bria_fibo_edit_1_5",
            prompt_text="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_14(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="bria_fibo_edit_1_5",
            prompt_text="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_15(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="ideogram_4_0",
            prompt_text="x",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_15(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="ideogram_4_0",
            prompt_text="x",
            output_count=1,
            quality="low",
            ratio="2048:2048",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_15(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="ideogram_4_0",
            prompt_text="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_15(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="ideogram_4_0",
            prompt_text="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_16(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="ideogram_4_5",
            prompt_text="x",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_16(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="ideogram_4_5",
            prompt_text="x",
            context_window="contextWindow",
            mask_uri="https://example.com/image.jpg",
            output_count=1,
            precise_edit=True,
            quality="very_low",
            ratio="1024:1024",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_16(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="ideogram_4_5",
            prompt_text="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_16(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="ideogram_4_5",
            prompt_text="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_17(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="seedream5_flash",
            prompt_text="x",
            ratio="1024:1024",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_17(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="seedream5_flash",
            prompt_text="x",
            ratio="1024:1024",
            output_count=1,
            output_format="png",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_17(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="seedream5_flash",
            prompt_text="x",
            ratio="1024:1024",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_17(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="seedream5_flash",
            prompt_text="x",
            ratio="1024:1024",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_18(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="nano_banana_2.1",
            prompt_text="x",
            ratio="1024:1024",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_18(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="nano_banana_2.1",
            prompt_text="x",
            ratio="1024:1024",
            output_count=1,
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "tag": "tag",
                }
            ],
            thinking_level="minimal",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_18(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="nano_banana_2.1",
            prompt_text="x",
            ratio="1024:1024",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_18(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="nano_banana_2.1",
            prompt_text="x",
            ratio="1024:1024",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_19(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="recraft_v4_1_flash",
            prompt_text="x",
            ratio="1024:1024",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_19(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="recraft_v4_1_flash",
            prompt_text="x",
            ratio="1024:1024",
            background_color="#E1CB97",
            colors=["#E1CB97"],
            output_count=1,
            output_format="webp",
            seed=0,
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_19(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="recraft_v4_1_flash",
            prompt_text="x",
            ratio="1024:1024",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_19(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="recraft_v4_1_flash",
            prompt_text="x",
            ratio="1024:1024",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_20(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="recraft_v4_1_vector",
            prompt_text="x",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_20(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="recraft_v4_1_vector",
            prompt_text="x",
            background_color="#E1CB97",
            colors=["#E1CB97"],
            ratio="1024:1024",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_20(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="recraft_v4_1_vector",
            prompt_text="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_20(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="recraft_v4_1_vector",
            prompt_text="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_21(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="ideogram_vector",
            prompt_text="promptText",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_21(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="ideogram_vector",
            prompt_text="promptText",
            quality="low",
            ratio="auto",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
            seed=0,
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_21(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="ideogram_vector",
            prompt_text="promptText",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_21(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="ideogram_vector",
            prompt_text="promptText",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_22(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="gpt_image_2_6_sunburst",
            prompt_text="x",
            ratio="2048:880",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_22(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="gpt_image_2_6_sunburst",
            prompt_text="x",
            ratio="2048:880",
            background="transparent",
            frame_count=2,
            frame_duration_ms=20,
            output_count=1,
            output_format="png",
            quality="low",
            reasoning_effort="low",
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "tag": "tag",
                }
            ],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_22(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="gpt_image_2_6_sunburst",
            prompt_text="x",
            ratio="2048:880",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_22(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="gpt_image_2_6_sunburst",
            prompt_text="x",
            ratio="2048:880",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_23(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="gpt_image_2_6_flare",
            prompt_text="x",
            ratio="2048:880",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_23(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="gpt_image_2_6_flare",
            prompt_text="x",
            ratio="2048:880",
            background="transparent",
            frame_count=2,
            frame_duration_ms=20,
            output_count=1,
            output_format="png",
            quality="low",
            reasoning_effort="low",
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "tag": "tag",
                }
            ],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_23(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="gpt_image_2_6_flare",
            prompt_text="x",
            ratio="2048:880",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_23(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="gpt_image_2_6_flare",
            prompt_text="x",
            ratio="2048:880",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_24(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="seedream5_pro_layers",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_24(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="seedream5_pro_layers",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
            optimize_prompt_mode="standard",
            output_format="png",
            prompt_text="x",
            resolution="auto",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_24(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="seedream5_pro_layers",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_24(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="seedream5_pro_layers",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_25(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="seedream5.5",
            prompt_text="x",
            ratio="1024:1024",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_25(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="seedream5.5",
            prompt_text="x",
            ratio="1024:1024",
            background="transparent",
            output_count=1,
            output_format="png",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_25(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="seedream5.5",
            prompt_text="x",
            ratio="1024:1024",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_25(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="seedream5.5",
            prompt_text="x",
            ratio="1024:1024",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_26(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="seedream5.5_layers",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_26(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="seedream5.5_layers",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
            max_images=2,
            output_format="png",
            prompt_text="x",
            resolution="auto",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_26(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="seedream5.5_layers",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_26(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="seedream5.5_layers",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_27(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="minimax_h3_image",
            prompt_text="x",
            ratio="1024:1024",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_27(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="minimax_h3_image",
            prompt_text="x",
            ratio="1024:1024",
            highspeed=True,
            output_count=1,
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_27(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="minimax_h3_image",
            prompt_text="x",
            ratio="1024:1024",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_27(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="minimax_h3_image",
            prompt_text="x",
            ratio="1024:1024",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_28(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="gemini_2.5_flash",
            prompt_text="x",
            ratio="1344:768",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_28(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="gemini_2.5_flash",
            prompt_text="x",
            ratio="1344:768",
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "tag": "tag",
                }
            ],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_28(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="gemini_2.5_flash",
            prompt_text="x",
            ratio="1344:768",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_28(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="gemini_2.5_flash",
            prompt_text="x",
            ratio="1344:768",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_29(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="ideogram_4_6",
            prompt_text="x",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_29(self, client: RunwayML) -> None:
        text_to_image = client.text_to_image.create(
            model="ideogram_4_6",
            prompt_text="x",
            background="transparent",
            context_window="contextWindow",
            magic_prompt="auto",
            mask_uri="https://example.com/image.jpg",
            output_count=1,
            precise_edit=True,
            quality="very_low",
            ratio="auto",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
            seed=0,
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_raw_response_create_overload_29(self, client: RunwayML) -> None:
        response = client.text_to_image.with_raw_response.create(
            model="ideogram_4_6",
            prompt_text="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_29(self, client: RunwayML) -> None:
        with client.text_to_image.with_streaming_response.create(
            model="ideogram_4_6",
            prompt_text="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncTextToImage:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create_overload_1(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="gen4_image_turbo",
            prompt_text="x",
            ratio="1024:1024",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_1(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="gen4_image_turbo",
            prompt_text="x",
            ratio="1024:1024",
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "tag": "tag",
                }
            ],
            content_moderation={"public_figure_threshold": "auto"},
            seed=0,
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_1(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="gen4_image_turbo",
            prompt_text="x",
            ratio="1024:1024",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_1(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="gen4_image_turbo",
            prompt_text="x",
            ratio="1024:1024",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_2(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="gen4_image",
            prompt_text="x",
            ratio="1024:1024",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_2(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="gen4_image",
            prompt_text="x",
            ratio="1024:1024",
            content_moderation={"public_figure_threshold": "auto"},
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "tag": "tag",
                }
            ],
            seed=0,
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_2(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="gen4_image",
            prompt_text="x",
            ratio="1024:1024",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_2(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="gen4_image",
            prompt_text="x",
            ratio="1024:1024",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_3(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="gpt_image_2",
            prompt_text="x",
            ratio="2048:880",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_3(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="gpt_image_2",
            prompt_text="x",
            ratio="2048:880",
            background="transparent",
            output_count=1,
            quality="low",
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "tag": "tag",
                }
            ],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_3(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="gpt_image_2",
            prompt_text="x",
            ratio="2048:880",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_3(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="gpt_image_2",
            prompt_text="x",
            ratio="2048:880",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_4(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="gemini_image3.1_flash",
            prompt_text="x",
            ratio="512:512",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_4(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="gemini_image3.1_flash",
            prompt_text="x",
            ratio="512:512",
            output_count=1,
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "subject": "object",
                    "tag": "tag",
                }
            ],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_4(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="gemini_image3.1_flash",
            prompt_text="x",
            ratio="512:512",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_4(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="gemini_image3.1_flash",
            prompt_text="x",
            ratio="512:512",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_5(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="muse_image",
            prompt_text="x",
            ratio="2352:1008",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_5(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="muse_image",
            prompt_text="x",
            ratio="2352:1008",
            output_count=1,
            output_format="webp",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_5(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="muse_image",
            prompt_text="x",
            ratio="2352:1008",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_5(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="muse_image",
            prompt_text="x",
            ratio="2352:1008",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_6(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="seedream5_pro",
            prompt_text="x",
            ratio="1024:1024",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_6(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="seedream5_pro",
            prompt_text="x",
            ratio="1024:1024",
            grounding=True,
            output_count=1,
            output_format="png",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_6(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="seedream5_pro",
            prompt_text="x",
            ratio="1024:1024",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_6(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="seedream5_pro",
            prompt_text="x",
            ratio="1024:1024",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_7(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="seedream5_lite",
            prompt_text="x",
            ratio="2048:2048",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_7(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="seedream5_lite",
            prompt_text="x",
            ratio="2048:2048",
            grounding=True,
            output_count=1,
            output_format="png",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_7(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="seedream5_lite",
            prompt_text="x",
            ratio="2048:2048",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_7(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="seedream5_lite",
            prompt_text="x",
            ratio="2048:2048",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_8(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="grok_imagine_image_2",
            prompt_text="x",
            ratio="1024:1024",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_8(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="grok_imagine_image_2",
            prompt_text="x",
            ratio="1024:1024",
            edit=True,
            output_count=1,
            quality="low",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_8(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="grok_imagine_image_2",
            prompt_text="x",
            ratio="1024:1024",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_8(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="grok_imagine_image_2",
            prompt_text="x",
            ratio="1024:1024",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_9(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="gemini_image3.1_flash_lite",
            prompt_text="x",
            ratio="1024:1024",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_9(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="gemini_image3.1_flash_lite",
            prompt_text="x",
            ratio="1024:1024",
            output_count=1,
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "subject": "object",
                    "tag": "tag",
                }
            ],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_9(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="gemini_image3.1_flash_lite",
            prompt_text="x",
            ratio="1024:1024",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_9(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="gemini_image3.1_flash_lite",
            prompt_text="x",
            ratio="1024:1024",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_10(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="gemini_image3_pro",
            prompt_text="xxx",
            ratio="1344:768",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_10(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="gemini_image3_pro",
            prompt_text="xxx",
            ratio="1344:768",
            output_count=1,
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "subject": "object",
                    "tag": "tag",
                }
            ],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_10(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="gemini_image3_pro",
            prompt_text="xxx",
            ratio="1344:768",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_10(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="gemini_image3_pro",
            prompt_text="xxx",
            ratio="1344:768",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_11(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="gpt_image_2_5_flare",
            prompt_text="x",
            ratio="2048:880",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_11(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="gpt_image_2_5_flare",
            prompt_text="x",
            ratio="2048:880",
            background="opaque",
            output_count=1,
            quality="low",
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "tag": "tag",
                }
            ],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_11(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="gpt_image_2_5_flare",
            prompt_text="x",
            ratio="2048:880",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_11(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="gpt_image_2_5_flare",
            prompt_text="x",
            ratio="2048:880",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_12(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="gpt_image_2_5_sunburst",
            prompt_text="x",
            ratio="2048:880",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_12(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="gpt_image_2_5_sunburst",
            prompt_text="x",
            ratio="2048:880",
            background="transparent",
            output_count=1,
            quality="low",
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "tag": "tag",
                }
            ],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_12(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="gpt_image_2_5_sunburst",
            prompt_text="x",
            ratio="2048:880",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_12(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="gpt_image_2_5_sunburst",
            prompt_text="x",
            ratio="2048:880",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_13(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="bria_fibo_1_5",
            prompt_text="x",
            ratio="1024:1024",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_13(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="bria_fibo_1_5",
            prompt_text="x",
            ratio="1024:1024",
            output_format="png",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
            seed=0,
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_13(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="bria_fibo_1_5",
            prompt_text="x",
            ratio="1024:1024",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_13(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="bria_fibo_1_5",
            prompt_text="x",
            ratio="1024:1024",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_14(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="bria_fibo_edit_1_5",
            prompt_text="x",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_14(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="bria_fibo_edit_1_5",
            prompt_text="x",
            output_format="png",
            ratio="1024:1024",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
            seed=0,
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_14(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="bria_fibo_edit_1_5",
            prompt_text="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_14(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="bria_fibo_edit_1_5",
            prompt_text="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_15(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="ideogram_4_0",
            prompt_text="x",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_15(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="ideogram_4_0",
            prompt_text="x",
            output_count=1,
            quality="low",
            ratio="2048:2048",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_15(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="ideogram_4_0",
            prompt_text="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_15(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="ideogram_4_0",
            prompt_text="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_16(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="ideogram_4_5",
            prompt_text="x",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_16(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="ideogram_4_5",
            prompt_text="x",
            context_window="contextWindow",
            mask_uri="https://example.com/image.jpg",
            output_count=1,
            precise_edit=True,
            quality="very_low",
            ratio="1024:1024",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_16(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="ideogram_4_5",
            prompt_text="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_16(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="ideogram_4_5",
            prompt_text="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_17(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="seedream5_flash",
            prompt_text="x",
            ratio="1024:1024",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_17(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="seedream5_flash",
            prompt_text="x",
            ratio="1024:1024",
            output_count=1,
            output_format="png",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_17(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="seedream5_flash",
            prompt_text="x",
            ratio="1024:1024",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_17(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="seedream5_flash",
            prompt_text="x",
            ratio="1024:1024",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_18(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="nano_banana_2.1",
            prompt_text="x",
            ratio="1024:1024",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_18(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="nano_banana_2.1",
            prompt_text="x",
            ratio="1024:1024",
            output_count=1,
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "tag": "tag",
                }
            ],
            thinking_level="minimal",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_18(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="nano_banana_2.1",
            prompt_text="x",
            ratio="1024:1024",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_18(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="nano_banana_2.1",
            prompt_text="x",
            ratio="1024:1024",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_19(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="recraft_v4_1_flash",
            prompt_text="x",
            ratio="1024:1024",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_19(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="recraft_v4_1_flash",
            prompt_text="x",
            ratio="1024:1024",
            background_color="#E1CB97",
            colors=["#E1CB97"],
            output_count=1,
            output_format="webp",
            seed=0,
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_19(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="recraft_v4_1_flash",
            prompt_text="x",
            ratio="1024:1024",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_19(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="recraft_v4_1_flash",
            prompt_text="x",
            ratio="1024:1024",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_20(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="recraft_v4_1_vector",
            prompt_text="x",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_20(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="recraft_v4_1_vector",
            prompt_text="x",
            background_color="#E1CB97",
            colors=["#E1CB97"],
            ratio="1024:1024",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_20(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="recraft_v4_1_vector",
            prompt_text="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_20(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="recraft_v4_1_vector",
            prompt_text="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_21(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="ideogram_vector",
            prompt_text="promptText",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_21(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="ideogram_vector",
            prompt_text="promptText",
            quality="low",
            ratio="auto",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
            seed=0,
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_21(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="ideogram_vector",
            prompt_text="promptText",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_21(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="ideogram_vector",
            prompt_text="promptText",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_22(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="gpt_image_2_6_sunburst",
            prompt_text="x",
            ratio="2048:880",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_22(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="gpt_image_2_6_sunburst",
            prompt_text="x",
            ratio="2048:880",
            background="transparent",
            frame_count=2,
            frame_duration_ms=20,
            output_count=1,
            output_format="png",
            quality="low",
            reasoning_effort="low",
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "tag": "tag",
                }
            ],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_22(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="gpt_image_2_6_sunburst",
            prompt_text="x",
            ratio="2048:880",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_22(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="gpt_image_2_6_sunburst",
            prompt_text="x",
            ratio="2048:880",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_23(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="gpt_image_2_6_flare",
            prompt_text="x",
            ratio="2048:880",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_23(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="gpt_image_2_6_flare",
            prompt_text="x",
            ratio="2048:880",
            background="transparent",
            frame_count=2,
            frame_duration_ms=20,
            output_count=1,
            output_format="png",
            quality="low",
            reasoning_effort="low",
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "tag": "tag",
                }
            ],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_23(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="gpt_image_2_6_flare",
            prompt_text="x",
            ratio="2048:880",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_23(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="gpt_image_2_6_flare",
            prompt_text="x",
            ratio="2048:880",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_24(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="seedream5_pro_layers",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_24(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="seedream5_pro_layers",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
            optimize_prompt_mode="standard",
            output_format="png",
            prompt_text="x",
            resolution="auto",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_24(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="seedream5_pro_layers",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_24(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="seedream5_pro_layers",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_25(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="seedream5.5",
            prompt_text="x",
            ratio="1024:1024",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_25(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="seedream5.5",
            prompt_text="x",
            ratio="1024:1024",
            background="transparent",
            output_count=1,
            output_format="png",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_25(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="seedream5.5",
            prompt_text="x",
            ratio="1024:1024",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_25(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="seedream5.5",
            prompt_text="x",
            ratio="1024:1024",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_26(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="seedream5.5_layers",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_26(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="seedream5.5_layers",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
            max_images=2,
            output_format="png",
            prompt_text="x",
            resolution="auto",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_26(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="seedream5.5_layers",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_26(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="seedream5.5_layers",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_27(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="minimax_h3_image",
            prompt_text="x",
            ratio="1024:1024",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_27(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="minimax_h3_image",
            prompt_text="x",
            ratio="1024:1024",
            highspeed=True,
            output_count=1,
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_27(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="minimax_h3_image",
            prompt_text="x",
            ratio="1024:1024",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_27(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="minimax_h3_image",
            prompt_text="x",
            ratio="1024:1024",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_28(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="gemini_2.5_flash",
            prompt_text="x",
            ratio="1344:768",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_28(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="gemini_2.5_flash",
            prompt_text="x",
            ratio="1344:768",
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "tag": "tag",
                }
            ],
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_28(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="gemini_2.5_flash",
            prompt_text="x",
            ratio="1344:768",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_28(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="gemini_2.5_flash",
            prompt_text="x",
            ratio="1344:768",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_29(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="ideogram_4_6",
            prompt_text="x",
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_29(self, async_client: AsyncRunwayML) -> None:
        text_to_image = await async_client.text_to_image.create(
            model="ideogram_4_6",
            prompt_text="x",
            background="transparent",
            context_window="contextWindow",
            magic_prompt="auto",
            mask_uri="https://example.com/image.jpg",
            output_count=1,
            precise_edit=True,
            quality="very_low",
            ratio="auto",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
            seed=0,
        )
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_29(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_image.with_raw_response.create(
            model="ideogram_4_6",
            prompt_text="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_image = await response.parse()
        assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_29(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_image.with_streaming_response.create(
            model="ideogram_4_6",
            prompt_text="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_image = await response.parse()
            assert_matches_type(TextToImageCreateResponse, text_to_image, path=["response"])

        assert cast(Any, response.is_closed) is True
