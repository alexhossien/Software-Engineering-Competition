import unittest
import asyncio
from Models.currentInfoModel import CurrentInfo as info
class unitTests(unittest.TestCase):
    
    def setUp(self): #unittest auto runs this method when performing tests
        self.info_model = info()
        asyncio.run(self.setUp2())
    async def setUp2(self): #set up for the unit tests
        ticker_symbol = 'TSLA'
        await self.info_model.update(ticker_symbol)

        self.vars = {
            'price': self.info_model.getPrice(ticker_symbol),
            'change': self.info_model.getChange(ticker_symbol),
            'percent_change': self.info_model.getChangePercent(ticker_symbol),
            'open_price': self.info_model.getOpen(ticker_symbol),
            'close_price': self.info_model.getPreviousClose(ticker_symbol),
            'high_price': self.info_model.getHigh(ticker_symbol),
            'low_price': self.info_model.getLow(ticker_symbol),
            'volume':float(self.info_model.getVolume(ticker_symbol))
        }
    def test_vals(self): #Since we cant test the values against any flat numbers(since they constantly change), we can check certain facts to make sure that all the values are of the correct format
        assertCount =0
        self.assertTrue(self.vars.get('high_price')>=self.vars.get('low_price')) #low price can never be higher than high price
        assertCount += 1
        keys = self.vars.keys()
        for i in self.vars:
            self.assertIsInstance(self.vars[i], float) #All values should be floats
            assertCount += 1

        expChange  = (self.vars.get('change')/self.vars.get('price'))*100

        self.assertAlmostEqual(self.vars.get('percent_change'), expChange, 1) #Checks to see if the percent change collected matches the expected value
        assertCount += 1
        print("\nSuccessful assertions: "+ str(assertCount))


if __name__ == '__main__':
    unittest.main() 
    