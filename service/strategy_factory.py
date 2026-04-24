from models.betting_strategy import FixedAmountStrategy, PercentageStrategy, MartingaleStrategy, ReverseMartingaleStrategy, FibonacciStrategy, DAlembertStrategy

class StrategyFactory:
    @staticmethod
    def create_strategy(strategy_name: str):
        strategy_name = strategy_name.strip()

        if strategy_name == 'Fixed':
            amount = float(input("Enter fixed amount: ").strip())
            return FixedAmountStrategy(amount)

        elif strategy_name == 'Percentage':
            percent = float(input("Enter percentage: ").strip())
            return PercentageStrategy(percent)

        elif strategy_name == 'Martingale':
            base = float(input("Enter base amount: ").strip())
            return MartingaleStrategy(base)

        elif strategy_name == 'ReverseMartingale':
            base = float(input("Enter base amount: ").strip())
            return ReverseMartingaleStrategy(base)

        elif strategy_name == 'Fibonacci':
            base = float(input("Enter base amount: ").strip())
            return FibonacciStrategy(base)

        elif strategy_name == 'DAlembert':
            base = float(input("Enter base amount: ").strip())
            return DAlembertStrategy(base)

        else:
            raise ValueError("Invalid strategy")