import argparse
from typing import Optional

from tqdm import tqdm

from .config import load_config, get_optional_int, ConfigError
from .farmer import Farmer
from .auth import login, AuthError


def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="farm_karma",
        description="Farm Studydrive karma by posting and upvoting answers.",
    )
    p.add_argument("--config", required=True, help="Path to JSON config file")
    p.add_argument("--karma", required=True, type=int, help="Amount of karma to farm")
    p.add_argument("--question-id", type=int, default=None, help="Existing question id to use")
    p.add_argument("--variant", action="store_true", help="Enable alternate rotation strategy")
    p.add_argument("--debug", action="store_true", help="Print debug responses/rates")
    p.add_argument("--timer", action="store_true", help="Print operation timings")
    return p


def run(*, config_path: str, karma: int, question_id: Optional[int], variant: bool, debug: bool, timer: bool) -> None:
    cfg = load_config(config_path)

    posting_session, _ = login(cfg["email"], cfg["password"])
    liking_session, _ = login(cfg["liker_email"], cfg["liker_password"])

    farmer = Farmer(
        posting_session=posting_session,
        liking_session=liking_session,
        course_id=int(cfg["course_id"]),
        question_text=str(cfg["question_text"]),
        question_id=question_id if question_id is not None else get_optional_int(cfg, "question_id"),
    )

    total_iters = max(1, int((karma + 9) // 10))
    with tqdm(total=total_iters, desc="Farming", unit="req") as bar:
        farmer.farm_karma(karma=karma, debug=debug, timer=timer, variant=variant, progress=bar)


def main() -> None:
    parser = build_arg_parser()
    args = parser.parse_args()
    try:
        run(
            config_path=args.config,
            karma=args.karma,
            question_id=args.question_id,
            variant=args.variant,
            debug=args.debug,
            timer=args.timer,
        )
    except ConfigError as e:
        print(f"Config error: {e}")
        raise SystemExit(2)
    except AuthError as e:
        print(f"Auth error: {e}")
        raise SystemExit(2)
    except KeyboardInterrupt:
        print("Aborted by user")


if __name__ == "__main__":
    main()
